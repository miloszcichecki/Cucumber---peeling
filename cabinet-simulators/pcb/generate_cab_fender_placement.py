#!/usr/bin/env python3
"""Generate provisional KiCad placement for the controlled R0.7 manifest.
Fabrication intent is SINGLE-SIDED: F.Cu only; B.Cu must remain unused.
This generator deliberately creates an unrouted placement/ratsnest, not a release.
All future crossovers must be explicit insulated THT wire links, never hidden B.Cu routes.
Run with KiCad's pcbnew Python module (Debian/Ubuntu package python3-pcbnew).
"""
import csv, re, sys, os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv")
OUT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
BOARD_W, BOARD_H = 58.0, 120.0
TOP_KEEP=5.0
GAP=0.8

def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST, newline="", encoding="utf-8") as f:
    rows=list(csv.DictReader(f))

board=pcbnew.BOARD()
board.SetFileName(OUT)
# Board outline: 58 x 120 mm CAD orientation for the controlling 120 x 58 mm card envelope.
pts=[(0,0),(BOARD_W,0),(BOARD_W,BOARD_H),(0,BOARD_H)]
for a,b in zip(pts,pts[1:]+pts[:1]):
    s=pcbnew.PCB_SHAPE()
    s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(v2(*a)); s.SetEnd(v2(*b))
    s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.05)); board.Add(s)

net_objects={}
for row in rows:
    raw=row["PinNetMap"]
    for net in re.findall(r"\d+=([A-Za-z0-9_+\-]+)", raw):
        if net not in ("NC",):
            net_objects.setdefault(net,None)
# include connector nets and power
for net in ["+12V","-12V","PWR_0V","AGND","TWIN_IN","TWIN_OUT","BASSMAN_IN","BASSMAN_OUT"]:
    net_objects.setdefault(net,None)
for i,name in enumerate(sorted(net_objects),1):
    n=pcbnew.NETINFO_ITEM(board,name); board.Add(n); net_objects[name]=n

def lib_and_name(fp):
    if ":" not in fp: raise ValueError("Bad footprint id "+fp)
    return fp.split(":",1)

def load_footprint(fp_id):
    lib, name = lib_and_name(fp_id)
    lib_path = os.path.join("/usr/share/kicad/footprints", lib + ".pretty")
    if not os.path.isdir(lib_path):
        raise RuntimeError("KiCad footprint library directory not found: " + lib_path)
    fp = pcbnew.FootprintLoad(lib_path, name)
    if fp is None:
        raise RuntimeError("KiCad footprint not found in " + lib_path + ": " + name)
    return fp

def get_bbox(fp):
    bb=fp.GetBoundingBox(False,False)
    return (pcbnew.ToMM(bb.GetWidth()),pcbnew.ToMM(bb.GetHeight()))

def assign_nets(fp, pinmap):
    for item in fp.Pads():
        num=item.GetNumber()
        net=pinmap.get(num)
        if net and net in net_objects:
            item.SetNet(net_objects[net])

def parse_pinmap(row):
    d={}
    for pin,net in re.findall(r"(?:^|[;: ])(\d+)=([A-Za-z0-9_+\-]+)", row["PinNetMap"]):
        if net!="NC": d[pin]=net
    return d

# Functional-zone placement: group by actual SourceRef/netlist block, never by Ref sort alone.
# Five sequential regions follow Twin LF -> Twin MFB -> Twin summer/Bassman LF
# -> Bassman LF output + B1/B2 -> Bassman B3/B4 + output.
# Each zone is packed independently, so components cannot drift into another signal block.
items=[]
for row in rows:
    if row["Ref"]=="J1":
        continue
    fp=load_footprint(row["Footprint"])
    fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
    fp.Reference().SetLayer(pcbnew.F_Fab)
    fp.Value().SetVisible(False)
    for graphic in fp.GraphicalItems():
        if graphic.GetLayer()==pcbnew.F_SilkS:
            graphic.SetLayer(pcbnew.F_Fab)
    assign_nets(fp,parse_pinmap(row))
    bb=fp.GetBoundingBox(False,False)
    w=pcbnew.ToMM(bb.GetWidth()); h=pcbnew.ToMM(bb.GetHeight())
    is_ic=row["Ref"].startswith("U")
    src=row.get("SourceRef","")

    if row["Ref"]=="U1" or src in ("C_TW_DIPOLE","R_TW_DIPOLE","C_TW_HP2_1","C_TW_HP2_2",
        "R_TW_HP2_1","R_TW_HP2_2","R_TW_FB","R_TW_GND","R_TW_ATTEN_SER","R_TW_ATTEN_SHUNT",
        "R_TW_LOAD","R_TW_INV_IN","R_TW_INV_FB","DECOUPLE_U1_POS","DECOUPLE_U1_NEG","BULK_POS","BULK_NEG","GROUND_STAR"):
        zone=0
    elif row["Ref"]=="U2" or src.startswith(("R_T1_","R_T2_","R_T3_","R_T4_","C_T1_","C_T2_","C_T3_","C_T4_")) or src in ("DECOUPLE_U2_POS","DECOUPLE_U2_NEG"):
        zone=1
    elif row["Ref"]=="U3" or src.startswith(("R_TW_DRY","R_T1_SUM","R_T2_SUM","R_T3_SUM","R_T4_SUM","R_TW_SUM","R_TW_LP","R_TW_OUT","C_TW_LP","C_BASS_DIP","R_BASS_DIP","C_BASS_HP2","R_BASS_HP2","R_BASS_ATTEN","R_BASS_LF_LOAD","DECOUPLE_U3_")):
        zone=2
    elif row["Ref"]=="U4" or src.startswith(("R_B_LOAD","R_B_INV","R_B1_","R_B2_","C_B1_","C_B2_","DECOUPLE_U4_")):
        zone=3
    elif row["Ref"]=="U5" or src.startswith(("R_B3_","R_B4_","C_B3_","C_B4_","R_B_DRY","R_B_SUM","R_B_LP","C_B_LP","R_B_OUT","DECOUPLE_U5_")):
        zone=4
    else:
        raise RuntimeError("No functional zone assigned for "+row["Ref"]+" SourceRef="+src)
    items.append({"row":row,"fp":fp,"w":w,"h":h,"is_ic":is_ic,"zone":zone})

# The controlling mechanical envelope is 58 x 120 mm in CAD coordinates
# (120 mm card depth x 58 mm card height). Keep the 5 mm top retention band
# clear and pack all THT components inside the remaining 53 x 103 mm field.
# Functional zones remain the placement priority/order, but packing is global
# so dense zones can use available width without enlarging the card.
ZONE_X0=2.5
ZONE_W=53.0
ZONE_Y=7.0
ZONE_H=103.0
GAP=0.45

# MaxRects Best-Short-Side-Fit packing, partitioned into five vertical
# functional columns. Each op-amp and its passives stay in their signal block.
# The 58 mm card width provides five 10.2 mm columns with 0.4 mm separators.
ZONE_X0=2.7
ZONE_Y=7.0
ZONE_W=10.2
ZONE_H=103.0
ZONE_GAP=0.4
GAP=0.35
EPS=1e-6

def prune_free(rects):
    rects=[r for r in rects if r[2]>0.05 and r[3]>0.05]
    keep=[]
    for i,a in enumerate(rects):
        ax,ay,aw,ah=a
        contained=False
        for j,b in enumerate(rects):
            if i==j: continue
            bx,by,bw,bh=b
            if ax>=bx-EPS and ay>=by-EPS and ax+aw<=bx+bw+EPS and ay+ah<=by+bh+EPS:
                contained=True
                break
        if not contained: keep.append(a)
    return keep

def split_maxrects(rects, used):
    ux,uy,uw,uh=used
    ur,ub=ux+uw,uy+uh
    out=[]
    for fx,fy,fw,fh in rects:
        fr,fb=fx+fw,fy+fh
        if ux>=fr-EPS or ur<=fx+EPS or uy>=fb-EPS or ub<=fy+EPS:
            out.append((fx,fy,fw,fh)); continue
        if ux>fx+EPS: out.append((fx,fy,ux-fx,fh))
        if ur<fr-EPS: out.append((ur,fy,fr-ur,fh))
        if uy>fy+EPS: out.append((fx,fy,fw,uy-fy))
        if ub<fb-EPS: out.append((fx,ub,fw,fb-ub))
    return prune_free(out)

zone_names=["TWIN_LF","TWIN_MFB_T1_T4","TWIN_SUMMER_AND_BASSMAN_LF",
            "BASSMAN_LF_OUTPUT_AND_B1_B2","BASSMAN_B3_B4_AND_OUTPUT"]
placed=[]
for zone in range(5):
    zx=ZONE_X0+zone*(ZONE_W+ZONE_GAP)
    free=[(zx,ZONE_Y,ZONE_W,ZONE_H)]
    group=sorted([q for q in items if q["zone"]==zone],
        key=lambda q:(0 if q["is_ic"] else 1,
                      -max(q["w"],q["h"]),-(q["w"]*q["h"]),q["row"]["Ref"]))
    for item in group:
        best=None
        orientations=[(item["w"],item["h"],0)]
        if not item["is_ic"] and abs(item["w"]-item["h"])>0.1:
            orientations.append((item["h"],item["w"],90))
        for fx,fy,fw,fh in free:
            for w,h,angle in orientations:
                pw,ph=w+GAP,h+GAP
                if pw<=fw+EPS and ph<=fh+EPS:
                    leftover_h=abs(fh-ph)
                    leftover_w=abs(fw-pw)
                    score=(min(leftover_w,leftover_h),max(leftover_w,leftover_h),fy,fx)
                    if best is None or score<best[0]:
                        best=(score,fx,fy,w,h,angle,pw,ph)
        if best is None:
            raise RuntimeError("120 x 58 mm CAB-FENDER functional column overflow at "+
                item["row"]["Ref"]+" in "+zone_names[zone]+
                " (footprint %.2f x %.2f mm)"%(item["w"],item["h"])+
                "; keep THT packages and the fixed card outline.")
        _,fx,fy,w,h,angle,pw,ph=best
        fp=item["fp"]
        if angle: fp.SetOrientationDegrees(angle)
        bb=fp.GetBoundingBox(False,False)
        target_x=fx+GAP/2
        target_y=fy+GAP/2
        fp.SetPosition(v2(target_x-pcbnew.ToMM(bb.GetX()),target_y-pcbnew.ToMM(bb.GetY())))
        board.Add(fp)
        placed.append((item["row"]["Ref"],zone_names[zone],target_x,target_y,w,h,angle))
        free=split_maxrects(free,(fx,fy,pw,ph))

# Keep the current 2x8 header only as a visual/electrical placeholder for the future
# HONGQIWEI 805 16P two-face card-edge interface. It is not a mating socket footprint.
row=next(r for r in rows if r["Ref"]=="J1")
j=load_footprint(row["Footprint"])
j.SetReference("J1"); j.SetValue(row["Value"])
j.Reference().SetLayer(pcbnew.F_Fab)
j.Value().SetVisible(False)
for graphic in j.GraphicalItems():
    if graphic.GetLayer()==pcbnew.F_SilkS:
        graphic.SetLayer(pcbnew.F_Fab)
assign_nets(j,parse_pinmap(row))
j.SetOrientationDegrees(90)
bb=j.GetBoundingBox(False,False)
jw=pcbnew.ToMM(bb.GetWidth()); jh=pcbnew.ToMM(bb.GetHeight())
target_x=(BOARD_W-jw)/2
target_y=BOARD_H-jh-0.45
j.SetPosition(v2(target_x-pcbnew.ToMM(bb.GetX()),target_y-pcbnew.ToMM(bb.GetY())))
board.Add(j)

# Single-layer design intent; no copper tracks are fabricated by this placement generator.
setup=board.GetDesignSettings()
setup.SetCopperLayerCount(2)  # KiCad internal stack minimum; fabrication uses F.Cu only, B.Cu is forbidden.
setup.SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)
with open(os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt"),"w",encoding="utf-8") as f:
    f.write("CAB-FENDER R0.7 first native KiCad placement\n")
    f.write("Board outline: 58 x 120 mm (120 mm card depth x 58 mm card height); top 5 mm retention band reserved; 2x8 interface placeholder rotated parallel to the 58 mm card edge.\n")
    f.write("Components placed: %d / %d (J1 temporary placeholder placed separately).\n"%(len(placed),len(rows)))
    f.write("Tracks: 0. This is placement + assigned pad-net data only, not a routed PCB.\n")
    f.write("DRC: not passed / not run as a release check. Do not fabricate.\n\n")
    for ref,zone,x0,y0,w0,h0,angle in placed: f.write("%s [%s] %.2f %.2f %.2f %.2f rot=%d\n"%(ref,zone,x0,y0,w0,h0,angle))
print("WROTE",OUT,"components",len(placed)+1)

# CI validation: KiCad package is expected to provide the pcbnew Python module.
