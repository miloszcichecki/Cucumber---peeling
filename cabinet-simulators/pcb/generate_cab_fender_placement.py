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
BOARD_W, BOARD_H = 120.0, 58.0
TOP_KEEP=5.0
GAP=0.8

def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST, newline="", encoding="utf-8") as f:
    rows=list(csv.DictReader(f))

board=pcbnew.BOARD()
board.SetFileName(OUT)
# Board outline: 120 x 58 mm, top retention band reserved by placement exclusion.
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

# Pack the fitted circuit into the usable 120 x 58 mm outline.
# Reserve the top 5 mm retention band and a bottom-centre connector zone.
# MaxRects placement is used because a simple shelf pack overflowed the available height.
items=[]
for row in rows:
    if row["Ref"]=="J1":
        continue
    fp=load_footprint(row["Footprint"])
    fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
    # Keep dense passive references on F.Fab for the assembly drawing; do not
    # create silkscreen collisions in this compact THT placement.
    fp.Reference().SetLayer(pcbnew.F_Fab)
    fp.Value().SetVisible(False)
    # Move footprint outlines/courtyard-like silk artwork to F.Fab.
    # F.SilkS is deliberately blank for copper-transfer fabrication.
    for graphic in fp.GraphicalItems():
        if graphic.GetLayer()==pcbnew.F_SilkS:
            graphic.SetLayer(pcbnew.F_Fab)
    assign_nets(fp,parse_pinmap(row))
    bb=fp.GetBoundingBox(False,False)
    w=pcbnew.ToMM(bb.GetWidth()); h=pcbnew.ToMM(bb.GetHeight())
    is_ic=row["Ref"].startswith("U")
    items.append({"row":row,"fp":fp,"w":w,"h":h,"is_ic":is_ic})

# Place largest footprints first; THT resistor/capacitor orientation may rotate 90 degrees.
items.sort(key=lambda q:(0 if q["is_ic"] else 1 if q["row"]["Ref"].startswith("C") else 2, -max(q["w"],q["h"]), -(q["w"]*q["h"]), q["row"]["Ref"]))
gap=0.35
free=[(3.0,6.0,114.0,41.0), (3.0,47.5,45.0,9.5), (72.0,47.5,45.0,9.5)]  # reserve the lower-centre 24 mm for J1 placeholder
placed=[]

def split_free_rects(free_rects, used):
    ux,uy,uw,uh=used
    ur,ub=ux+uw,uy+uh
    out=[]
    for fx,fy,fw,fh in free_rects:
        fr,fb=fx+fw,fy+fh
        if ux>=fr or ur<=fx or uy>=fb or ub<=fy:
            out.append((fx,fy,fw,fh))
            continue
        if ux>fx: out.append((fx,fy,ux-fx,fh))
        if ur<fr: out.append((ur,fy,fr-ur,fh))
        if uy>fy: out.append((fx,fy,fw,uy-fy))
        if ub<fb: out.append((fx,ub,fw,fb-ub))
    # Remove zero-sized and contained free rectangles.
    out=[r for r in out if r[2]>0.05 and r[3]>0.05]
    keep=[]
    for i,a in enumerate(out):
        ax,ay,aw,ah=a
        contained=False
        for j,b in enumerate(out):
            if i==j: continue
            bx,by,bw,bh=b
            if ax>=bx-1e-6 and ay>=by-1e-6 and ax+aw<=bx+bw+1e-6 and ay+ah<=by+bh+1e-6:
                contained=True; break
        if not contained: keep.append(a)
    return keep

for item in items:
    best=None
    orientations=[(item["w"],item["h"],0)]
    if not item["is_ic"] and abs(item["w"]-item["h"])>0.1:
        orientations.append((item["h"],item["w"],90))
    for fx,fy,fw,fh in free:
        for w,h,angle in orientations:
            pw,ph=w+gap,h+gap
            if pw<=fw and ph<=fh:
                short=min(fw-pw,fh-ph)
                long=max(fw-pw,fh-ph)
                area_fit=fw*fh-pw*ph
                score=(area_fit,short,long,fy,fx)
                if best is None or score<best[0]:
                    best=(score,fx,fy,w,h,angle,pw,ph)
    if best is None:
        raise RuntimeError("MaxRects placement overflow at "+item["row"]["Ref"]+
                           "; remaining free rectangles="+str(free[:8]))
    _,fx,fy,w,h,angle,pw,ph=best
    fp=item["fp"]
    if angle:
        fp.SetOrientationDegrees(angle)
    bb=fp.GetBoundingBox(False,False)
    # Position is the footprint anchor, not its bounding-box centre; offset explicitly.
    target_x=fx+gap/2
    target_y=fy+gap/2
    fp.SetPosition(v2(target_x-pcbnew.ToMM(bb.GetX()),target_y-pcbnew.ToMM(bb.GetY())))
    board.Add(fp)
    placed.append((item["row"]["Ref"],target_x,target_y,w,h,angle))
    free=split_free_rects(free,(fx,fy,pw,ph))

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
    f.write("Board outline: 120 x 58 mm; top 5 mm retention band reserved.\n")
    f.write("Components placed: %d / %d (J1 temporary placeholder placed separately).\n"%(len(placed),len(rows)))
    f.write("Tracks: 0. This is placement + assigned pad-net data only, not a routed PCB.\n")
    f.write("DRC: not passed / not run as a release check. Do not fabricate.\n\n")
    for ref,x0,y0,w0,h0,angle in placed: f.write("%s %.2f %.2f %.2f %.2f\n"%(ref,x0,y0,w0,h0))
print("WROTE",OUT,"components",len(placed)+1)

# CI validation: KiCad package is expected to provide the pcbnew Python module.
