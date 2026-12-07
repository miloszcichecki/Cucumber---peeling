#!/usr/bin/env python3
"""Experimental functional-zone placement for CAB-FENDER R0.7.
Creates a separate candidate board; does not overwrite the baseline placement.
No copper routing or fabrication release is implied.
Run under KiCad's pcbnew Python module.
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
for net in ["+12V","-12V","PWR_0V","AGND","TWIN_IN","TWIN_OUT","BASSMAN_IN","BASSMAN_OUT"]:
    net_names.add(net)
nets={}
for name in sorted(net_names):
    obj=pcbnew.NETINFO_ITEM(board,name); board.Add(obj); nets[name]=obj

def load_fp(fp_id):
    lib,name=fp_id.split(":",1)
    path=os.path.join("/usr/share/kicad/footprints",lib+".pretty")
    fp=pcbnew.FootprintLoad(path,name)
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
    if ref=="U2" or src.startswith("DECOUPLE_U2_") or re.search(r"_[T][1-4]_(IN|GND|FB|OUT|INV)$",src) or re.search(r"_T[1-4]_(OUT|INV)$",src):
        return "TWIN_MFB"
    if ref=="U3" or src.startswith("DECOUPLE_U3_") or any(t in src for t in ("TW_DRY","T1_SUM","T2_SUM","T3_SUM","T4_SUM","TW_SUM","TW_LP","TW_OUT","BASS_DIP","BASS_HP2","BASS_ATTEN","BASS_LF_LOAD","B_LOAD","B_INV")):
        return "TWIN_SUM_BASS_LF"
    if ref=="U4" or src.startswith("DECOUPLE_U4_") or re.search(r"_B[1-4]_(IN|GND|FB|OUT|INV)$",src):
        return "BASS_MFB"
    if ref=="U5" or src.startswith("DECOUPLE_U5_") or any(t in src for t in ("B_DRY","B1_SUM","B2_SUM","B3_SUM","B4_SUM","B_SUM","B_LP","B_OUT")):
        return "BASS_SUM_LP"
    raise RuntimeError("No functional zone for "+ref+" / "+src)

zones={
 "TWIN_LF_HP":(2.5,7.0,21.0,38.0),
 "TWIN_MFB":(24.0,7.0,21.0,38.0),
 "TWIN_SUM_BASS_LF":(45.5,7.0,29.0,38.0),
 "BASS_MFB":(75.5,7.0,21.0,38.0),
 "BASS_SUM_LP":(97.0,7.0,20.5,38.0),
 "POWER":(3.0,46.0,22.0,10.0)
}
groups={k:[] for k in zones}
for row in rows:
    z=zone(row)
    if z=="J1": continue
    fp=load_fp(row["Footprint"])
    fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
    for pad in fp.Pads():
        net=pinmap(row).get(pad.GetNumber())
        if net in nets: pad.SetNet(nets[net])
    bb=fp.GetBoundingBox(False,False)
    w=pcbnew.ToMM(bb.GetWidth()); h=pcbnew.ToMM(bb.GetHeight())
    groups[z].append({"row":row,"fp":fp,"w":w,"h":h})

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

placed=[]
for z,rect in zones.items():
    x,y,w,h=rect
    free=[rect]
    items=sorted(groups[z],key=lambda q:(0 if q["row"]["Ref"].startswith("U") else 1,-q["w"]*q["h"],-max(q["w"],q["h"]),q["row"]["Ref"]))
    for item in items:
        best=None
        orientations=[(item["w"],item["h"],0)]
        if not item["row"]["Ref"].startswith("U") and abs(item["w"]-item["h"])>0.1:
            orientations.append((item["h"],item["w"],90))
        for fx,fy,fw,fh in free:
            for pw0,ph0,angle in orientations:
                pw,ph=pw0+GAP,ph0+GAP
                if pw<=fw and ph<=fh:
                    score=(fw*fh-pw*ph,min(fw-pw,fh-ph),max(fw-pw,fh-ph),fy,fx)
                    if best is None or score<best[0]:
                        best=(score,fx,fy,pw0,ph0,angle,pw,ph)
        if best is None:
            raise RuntimeError("Zone overflow: "+z+" at "+item["row"]["Ref"]+"; items="+str(len(items)))
        _,fx,fy,pw0,ph0,angle,pw,ph=best
        fp=item["fp"]
        if angle: fp.SetOrientationDegrees(angle)
        bb=fp.GetBoundingBox(False,False)
        tx,ty=fx+GAP/2,fy+GAP/2
        fp.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
        board.Add(fp)
        placed.append((z,item["row"]["Ref"],tx,ty,pw0,ph0,angle))
        free=split_free(free,(fx,fy,pw,ph))

# Keep the existing 2x8 symbol only as a visual placeholder; real 805 edge geometry is OPEN.
jrow=next(r for r in rows if r["Ref"]=="J1")
j=load_fp(jrow["Footprint"]); j.SetReference("J1"); j.SetValue("805 16P — MECHANICAL PLACEHOLDER")
for pad in j.Pads():
    net=pinmap(jrow).get(pad.GetNumber())
    if net in nets: pad.SetNet(nets[net])
j.SetOrientationDegrees(90)
bb=j.GetBoundingBox(False,False)
jw=pcbnew.ToMM(bb.GetWidth()); jh=pcbnew.ToMM(bb.GetHeight())
tx=(W-jw)/2; ty=H-jh-0.35
j.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
board.Add(j)

setup=board.GetDesignSettings()
setup.SetCopperLayerCount(2)
setup.SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)
with open(REPORT,"w",encoding="utf-8") as f:
    f.write("CAB-FENDER R0.7 functional-zone placement candidate R0.1\n")
    f.write("No copper tracks/vias; not a fabrication release.\n")
    f.write("Top 5 mm retention band preserved. J1 remains a non-mating placeholder.\n")
    f.write("Zones: Twin LF/HP -> Twin MFB -> Twin summer/LP + Bassman LF/HP -> Bassman MFB -> Bassman summer/LP.\n")
    f.write("Power entry zone contains C37/C38 and R68.\n")
    f.write("Placed %d fitted devices plus J1.\n\n"%len(placed))
    for z,ref,x,y,w,h,a in placed:
        f.write("%s,%s,%.2f,%.2f,%.2f,%.2f,%d\n"%(z,ref,x,y,w,h,a))
print("WROTE",OUT,"functional-zone placements",len(placed)+1)
