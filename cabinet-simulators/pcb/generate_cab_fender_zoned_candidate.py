#!/usr/bin/env python3
"""Soft functional-zone placement candidate for CAB-FENDER R0.7.
All components are packed globally to avoid artificial per-zone overflow;
a zone-centre penalty keeps the signal-flow groups locally clustered.
The candidate is separate from the preserved baseline and is not routed.
"""
import csv, os, re
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv")
OUT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_ZONED_CANDIDATE_R0.1.kicad_pcb")
REPORT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_ZONED_CANDIDATE_REPORT_R0.1.txt")
W,H=120.0,58.0
GAP=0.45

def mm(x): return pcbnew.FromMM(float(x))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))

board=pcbnew.BOARD()
board.SetFileName(OUT)
corners=[(0,0),(W,0),(W,H),(0,H)]
for a,b in zip(corners,corners[1:]+corners[:1]):
    edge=pcbnew.PCB_SHAPE()
    edge.SetShape(pcbnew.SHAPE_T_SEGMENT)
    edge.SetStart(v2(*a)); edge.SetEnd(v2(*b))
    edge.SetLayer(pcbnew.Edge_Cuts); edge.SetWidth(mm(0.05))
    board.Add(edge)

net_names=set()
for row in rows:
    for _,net in re.findall(r"(?:^|[;: ])(\d+)=([A-Za-z0-9_+\-]+)",row["PinNetMap"]):
        if net!="NC": net_names.add(net)
nets={}
for name in sorted(net_names):
    obj=pcbnew.NETINFO_ITEM(board,name); board.Add(obj); nets[name]=obj

def load_fp(fp_id):
    lib,name=fp_id.split(":",1)
    fp=pcbnew.FootprintLoad(os.path.join("/usr/share/kicad/footprints",lib+".pretty"),name)
    if fp is None: raise RuntimeError("Missing footprint: "+fp_id)
    return fp

def pinmap(row):
    return {p:n for p,n in re.findall(r"(?:^|[;: ])(\d+)=([A-Za-z0-9_+\-]+)",row["PinNetMap"]) if n!="NC"}

def zone(row):
    ref=row["Ref"]; src=row["SourceRef"]
    if ref=="J1": return "J1"
    if ref in ("C37","C38","R68"): return "POWER"
    if ref=="U1" or src.startswith("DECOUPLE_U1_") or src in ("C_TW_DIPOLE","R_TW_DIPOLE") or any(t in src for t in ("TW_HP2","TW_FB","TW_GND","TW_ATTEN","TW_LOAD","TW_INV")):
        return "TWIN_LF_HP"
    if ref=="U2" or src.startswith("DECOUPLE_U2_") or re.search(r"_T[1-4]_(IN|GND|FB|OUT|INV)$",src):
        return "TWIN_MFB"
    if ref=="U3" or src.startswith("DECOUPLE_U3_") or any(t in src for t in ("TW_DRY","T1_SUM","T2_SUM","T3_SUM","T4_SUM","TW_SUM","TW_LP","TW_OUT","BASS_DIP","BASS_HP2","BASS_ATTEN","BASS_LF_LOAD","B_LOAD","B_INV")):
        return "TWIN_SUM_BASS_LF"
    if ref=="U4" or src.startswith("DECOUPLE_U4_") or re.search(r"_B[1-4]_(IN|GND|FB|OUT|INV)$",src):
        return "BASS_MFB"
    if ref=="U5" or src.startswith("DECOUPLE_U5_") or any(t in src for t in ("B_DRY","B1_SUM","B2_SUM","B3_SUM","B4_SUM","B_SUM","B_LP","B_OUT")):
        return "BASS_SUM_LP"
    raise RuntimeError("No functional zone for "+ref+" / "+src)

rows_by_zone={k:[] for k in ("TWIN_LF_HP","TWIN_MFB","TWIN_SUM_BASS_LF","BASS_MFB","BASS_SUM_LP","POWER")}
for row in rows:
    z=zone(row)
    if z!="J1": rows_by_zone[z].append(row)

groups={k:[] for k in rows_by_zone}
for z,items in rows_by_zone.items():
    for row in items:
        fp=load_fp(row["Footprint"])
        fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
        nets_for_pads=pinmap(row)
        for pad in fp.Pads():
            net=nets_for_pads.get(pad.GetNumber())
            if net in nets: pad.SetNet(nets[net])
        bb=fp.GetBoundingBox(False,False)
        groups[z].append({"row":row,"fp":fp,"w":pcbnew.ToMM(bb.GetWidth()),"h":pcbnew.ToMM(bb.GetHeight())})

def split_free(free,used):
    ux,uy,uw,uh=used; ur,ub=ux+uw,uy+uh; out=[]
    for fx,fy,fw,fh in free:
        fr,fb=fx+fw,fy+fh
        if ux>=fr or ur<=fx or uy>=fb or ub<=fy:
            out.append((fx,fy,fw,fh)); continue
        if ux>fx: out.append((fx,fy,ux-fx,fh))
        if ur<fr: out.append((ur,fy,fr-ur,fh))
        if uy>fy: out.append((fx,fy,fw,uy-fy))
        if ub<fb: out.append((fx,ub,fw,fb-ub))
    out=[r for r in out if r[2]>0.05 and r[3]>0.05]
    keep=[]
    for i,a in enumerate(out):
        ax,ay,aw,ah=a
        if not any(i!=j and ax>=b[0]-1e-6 and ay>=b[1]-1e-6 and ax+aw<=b[0]+b[2]+1e-6 and ay+ah<=b[1]+b[3]+1e-6 for j,b in enumerate(out)):
            keep.append(a)
    return keep

# Place the five IC packages in a dedicated top row in signal-flow order.
# This keeps the largest footprints out of the passive packing field.
ic_x={"U1":3.0,"U2":26.0,"U3":49.0,"U4":72.0,"U5":95.0}
placed=[]
for z in list(groups):
    for item in list(groups[z]):
        ref=item["row"]["Ref"]
        if ref in ic_x:
            fp=item["fp"]
            bb=fp.GetBoundingBox(False,False)
            tx,ty=ic_x[ref],7.5
            fp.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
            board.Add(fp)
            placed.append((z,ref,tx,ty,item["w"],item["h"],0))
            groups[z].remove(item)

# Main passive field plus lower side bands. The centre-bottom J1 keepout is
# preserved; the power-entry components use their own lower-left zone.
main_free=[
    (2.5,6.5,115.0,41.5),
    (23.5,48.5,94.0,6.0),
    (23.5,54.7,26.0,3.1),
    (70.5,54.7,47.0,3.1)
]
for z,ref,x,y,w,h,a in placed:
    main_free=split_free(main_free,(x-GAP/2,y-GAP/2,w+GAP,h+GAP))
centres={"TWIN_LF_HP":13.0,"TWIN_MFB":34.0,"TWIN_SUM_BASS_LF":59.0,"BASS_MFB":85.0,"BASS_SUM_LP":108.0}
order=sorted(centres,key=lambda z:len(groups[z]),reverse=True)
for z in order:
    items=sorted(groups[z],key=lambda q:(-q["w"]*q["h"],-max(q["w"],q["h"]),q["row"]["Ref"]))
    for item in items:
        orientations=[(item["w"],item["h"],0)]
        if abs(item["w"]-item["h"])>0.1: orientations.append((item["h"],item["w"],90))
        best=None
        for fx,fy,fw,fh in main_free:
            for pw0,ph0,angle in orientations:
                pw,ph=pw0+GAP,ph0+GAP
                if pw<=fw and ph<=fh:
                    cx=fx+pw0/2
                    score=(fw*fh-pw*ph,abs(cx-centres[z]),min(fw-pw,fh-ph),fy,fx)
                    if best is None or score<best[0]: best=(score,fx,fy,pw0,ph0,angle,pw,ph)
        if best is None:
            raise RuntimeError("Main-field overflow: "+z+" at "+item["row"]["Ref"]+"; items="+str(len(items)))
        _,fx,fy,pw0,ph0,angle,pw,ph=best
        fp=item["fp"]
        if angle: fp.SetOrientationDegrees(angle)
        bb=fp.GetBoundingBox(False,False)
        tx,ty=fx+GAP/2,fy+GAP/2
        fp.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
        board.Add(fp)
        placed.append((z,item["row"]["Ref"],tx,ty,pw0,ph0,angle))
        main_free=split_free(main_free,(fx,fy,pw,ph))

# Power-entry parts are deliberately isolated in the lower-left zone.
power_free=[(3.0,48.5,19.0,8.5)]
for item in sorted(groups["POWER"],key=lambda q:-q["w"]*q["h"]):
    orientations=[(item["w"],item["h"],0),(item["h"],item["w"],90)]
    best=None
    for fx,fy,fw,fh in power_free:
        for pw0,ph0,angle in orientations:
            pw,ph=pw0+GAP,ph0+GAP
            if pw<=fw and ph<=fh:
                score=(fw*fh-pw*ph,min(fw-pw,fh-ph),fy,fx)
                if best is None or score<best[0]: best=(score,fx,fy,pw0,ph0,angle,pw,ph)
    if best is None: raise RuntimeError("Power-entry zone overflow at "+item["row"]["Ref"])
    _,fx,fy,pw0,ph0,angle,pw,ph=best
    fp=item["fp"]
    if angle: fp.SetOrientationDegrees(angle)
    bb=fp.GetBoundingBox(False,False)
    tx,ty=fx+GAP/2,fy+GAP/2
    fp.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
    board.Add(fp); placed.append(("POWER",item["row"]["Ref"],tx,ty,pw0,ph0,angle))
    power_free=split_free(power_free,(fx,fy,pw,ph))

# J1 is a generic horizontal placeholder only; it is not the 805 mating footprint.
jrow=next(r for r in rows if r["Ref"]=="J1")
j=load_fp(jrow["Footprint"]); j.SetReference("J1"); j.SetValue("805 16P — MECHANICAL PLACEHOLDER")
for pad in j.Pads():
    net=pinmap(jrow).get(pad.GetNumber())
    if net in nets: pad.SetNet(nets[net])
j.SetOrientationDegrees(0)
bb=j.GetBoundingBox(False,False)
jw=pcbnew.ToMM(bb.GetWidth()); jh=pcbnew.ToMM(bb.GetHeight())
tx=(W-jw)/2; ty=H-jh-0.35
j.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
board.Add(j)

board.GetDesignSettings().SetCopperLayerCount(2)
board.GetDesignSettings().SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)
# Emit measured group bounding boxes to show whether the intended zones remain local.
bounds={}
for z,ref,x,y,w,h,a in placed:
    if z not in bounds: bounds[z]=[x,y,x+w,y+h,0]
    b=bounds[z]; b[0]=min(b[0],x); b[1]=min(b[1],y); b[2]=max(b[2],x+w); b[3]=max(b[3],y+h); b[4]+=1
with open(REPORT,"w",encoding="utf-8") as f:
    f.write("CAB-FENDER R0.7 soft functional-zone placement candidate R0.2\n")
    f.write("Global MaxRects packing with soft signal-flow X-centre preferences.\n")
    f.write("No copper tracks/vias; not a fabrication release.\n")
    f.write("J1 is a generic horizontal placeholder, not a mating 805 footprint.\n")
    f.write("Top 6.5 mm retention band preserved; C37/C38/R68 isolated at lower-left power-entry zone.\n")
    f.write("Placed %d fitted devices plus J1.\n\n"%(len(placed)))
    for z,b in bounds.items():
        f.write("%s: count=%d bbox=(%.2f,%.2f)-(%.2f,%.2f)\n"%(z,b[4],b[0],b[1],b[2],b[3]))
    f.write("\nRef,zone,x,y,width,height,rotation_deg\n")
    for z,ref,x,y,w,h,a in placed:
        f.write("%s,%s,%.2f,%.2f,%.2f,%.2f,%d\n"%(ref,z,x,y,w,h,a))
print("WROTE",OUT,"soft functional-zone placements",len(placed)+1)
