#!/usr/bin/env python3
"""Functional-zone CAB-FENDER placement candidate using baseline-tested MaxRects.
The signal-flow zones are soft preferences; all footprints remain inside the proven
usable board regions. This is a placement/ratsnest only, never a fabrication release.
"""
import csv, os, re
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv")
OUT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_ZONED_CANDIDATE_R0.1.kicad_pcb")
REPORT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_ZONED_CANDIDATE_REPORT_R0.1.txt")
W,H=120.0,58.0
GAP=0.30

def mm(x): return pcbnew.FromMM(float(x))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))

board=pcbnew.BOARD(); board.SetFileName(OUT)
pts=[(0,0),(W,0),(W,H),(0,H)]
for a,b in zip(pts,pts[1:]+pts[:1]):
    e=pcbnew.PCB_SHAPE(); e.SetShape(pcbnew.SHAPE_T_SEGMENT)
    e.SetStart(v2(*a)); e.SetEnd(v2(*b)); e.SetLayer(pcbnew.Edge_Cuts); e.SetWidth(mm(0.05)); board.Add(e)

net_names=set()
for row in rows:
    for _,net in re.findall(r"(?:^|[;: ])(\d+)=([A-Za-z0-9_+\-]+)",row["PinNetMap"]):
        if net!="NC": net_names.add(net)
nets={}
for name in sorted(net_names):
    n=pcbnew.NETINFO_ITEM(board,name); board.Add(n); nets[name]=n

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
    if ref=="U3" or src.startswith("DECOUPLE_U3_") or any(t in src for t in ("TW_DRY","T1_SUM","T2_SUM","T3_SUM","T4_SUM","TW_SUM","TW_LP","TW_OUT")):
        return "TWIN_SUM_LP"
    if any(t in src for t in ("BASS_DIP","BASS_HP2","BASS_ATTEN","BASS_LF_LOAD","B_LOAD","B_INV")):
        return "BASS_LF_HP"
    if ref=="U4" or src.startswith("DECOUPLE_U4_") or re.search(r"_B[1-4]_(IN|GND|FB|OUT|INV)$",src):
        return "BASS_MFB"
    if ref=="U5" or src.startswith("DECOUPLE_U5_") or any(t in src for t in ("B_DRY","B1_SUM","B2_SUM","B3_SUM","B4_SUM","B_SUM","B_LP","B_OUT")):
        return "BASS_SUM_LP"
    raise RuntimeError("No functional zone for "+ref+" / "+src)

zone_order={"POWER":-1,"TWIN_LF_HP":0,"TWIN_MFB":1,"TWIN_SUM_LP":2,"BASS_LF_HP":3,"BASS_MFB":4,"BASS_SUM_LP":5}
zone_centre={"POWER":18.0,"TWIN_LF_HP":12.0,"TWIN_MFB":31.0,"TWIN_SUM_LP":50.0,"BASS_LF_HP":69.0,"BASS_MFB":88.0,"BASS_SUM_LP":107.0}

items=[]
for row in rows:
    if row["Ref"]=="J1": continue
    z=zone(row)
    fp=load_fp(row["Footprint"])
    fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
    fp.Reference().SetLayer(pcbnew.F_Fab)
    fp.Value().SetVisible(False)
    pmap=pinmap(row)
    for pad in fp.Pads():
        n=pmap.get(pad.GetNumber())
        if n in nets: pad.SetNet(nets[n])
    bb=fp.GetBoundingBox(False,False)
    w=pcbnew.ToMM(bb.GetWidth()); h=pcbnew.ToMM(bb.GetHeight())
    is_ic=row["Ref"].startswith("U")
    is_cap=row["Ref"].startswith("C")
    items.append({"row":row,"zone":z,"fp":fp,"w":w,"h":h,"is_ic":is_ic,"is_cap":is_cap})

# Anchor all five dual-op-amp packages across the top edge in signal-flow order.
# Rotate them to a low-profile row; this prevents the auto-packer clustering all ICs.
placed=[]
ic_x={"U1":3.0,"U2":26.0,"U3":49.0,"U4":72.0,"U5":95.0}
for item in list(items):
    if item["is_ic"]:
        ref=item["row"]["Ref"]
        fp=item["fp"]; fp.SetOrientationDegrees(90)
        bb=fp.GetBoundingBox(False,False)
        tx,ty=ic_x[ref],6.0
        fp.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
        board.Add(fp)
        placed.append((ref,item["zone"],tx,ty,pcbnew.ToMM(bb.GetWidth()),pcbnew.ToMM(bb.GetHeight()),90))
        items.remove(item)

# Preserve the proven component priority for the remaining passives.
zone_counts={z:sum(1 for q in items if q["zone"]==z) for z in zone_order}
items.sort(key=lambda q:(0 if q["is_cap"] else 1,0 if q["zone"]=="POWER" else 1,
                         -zone_counts[q["zone"]],zone_order[q["zone"]],
                         -max(q["w"],q["h"]),-(q["w"]*q["h"]),q["row"]["Ref"]))

free=[(3.0,6.0,114.0,41.0),(3.0,47.5,45.0,9.5),(72.0,47.5,45.0,9.5)]
def split_free_rects(free_rects,used):
    ux,uy,uw,uh=used; ur,ub=ux+uw,uy+uh; out=[]
    for fx,fy,fw,fh in free_rects:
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

# Reserve the anchored IC row before packing passives.
for ref,z,x,y,w,h,a in placed:
    free=split_free_rects(free,(x-GAP/2,y-GAP/2,w+GAP,h+GAP))

for item in items:
    best=None
    orientations=[(item["w"],item["h"],0)]
    if not item["is_ic"] and abs(item["w"]-item["h"])>0.1:
        orientations.append((item["h"],item["w"],90))
    for fx,fy,fw,fh in free:
        for w,h,angle in orientations:
            pw,ph=w+GAP,h+GAP
            if pw<=fw and ph<=fh:
                short=min(fw-pw,fh-ph); long=max(fw-pw,fh-ph)
                area_fit=fw*fh-pw*ph
                cx=fx+w/2
                score=(area_fit+200.0*abs(cx-zone_centre[item["zone"]]),short,long,fy,fx)
                if best is None or score<best[0]: best=(score,fx,fy,w,h,angle,pw,ph)
    if best is None:
        raise RuntimeError("Functional-zone MaxRects overflow at "+item["row"]["Ref"]+
                           "; zone="+item["zone"]+"; free="+str(free[:8]))
    _,fx,fy,w,h,angle,pw,ph=best
    fp=item["fp"]
    if angle: fp.SetOrientationDegrees(angle)
    bb=fp.GetBoundingBox(False,False)
    tx,ty=fx+GAP/2,fy+GAP/2
    fp.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
    board.Add(fp)
    placed.append((item["row"]["Ref"],item["zone"],tx,ty,w,h,angle))
    free=split_free_rects(free,(fx,fy,pw,ph))

# J1 is a generic visual/electrical placeholder, not a mating 805 footprint.
jrow=next(r for r in rows if r["Ref"]=="J1")
j=load_fp(jrow["Footprint"]); j.SetReference("J1"); j.SetValue("805 16P — MECHANICAL PLACEHOLDER")
j.Reference().SetLayer(pcbnew.F_Fab)
j.Value().SetVisible(False)
for pad in j.Pads():
    n=pinmap(jrow).get(pad.GetNumber())
    if n in nets: pad.SetNet(nets[n])
j.SetOrientationDegrees(90)
bb=j.GetBoundingBox(False,False)
jw=pcbnew.ToMM(bb.GetWidth()); jh=pcbnew.ToMM(bb.GetHeight())
tx=(W-jw)/2; ty=H-jh-0.45
j.SetPosition(v2(tx-pcbnew.ToMM(bb.GetX()),ty-pcbnew.ToMM(bb.GetY())))
board.Add(j)

board.GetDesignSettings().SetCopperLayerCount(2)
board.GetDesignSettings().SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)
bounds={}
for ref,z,x,y,w,h,a in placed:
    if z not in bounds: bounds[z]=[x,y,x+w,y+h,0]
    b=bounds[z]; b[0]=min(b[0],x); b[1]=min(b[1],y); b[2]=max(b[2],x+w); b[3]=max(b[3],y+h); b[4]+=1
with open(REPORT,"w",encoding="utf-8") as f:
    f.write("CAB-FENDER R0.7 functional-zone placement candidate R0.3\n")
    f.write("Baseline-tested MaxRects regions; functional zone is a soft locality preference.\n")
    f.write("No copper tracks/vias; not a fabrication release.\n")
    f.write("J1 is a generic 2x8 placeholder, not the mating HONGQIWEI 805 footprint.\n")
    f.write("Top 5 mm retention band and lower-centre J1 zone preserved.\n")
    f.write("Placed %d fitted devices plus J1.\n\n"%len(placed))
    for z,b in bounds.items():
        f.write("%s: count=%d bbox=(%.2f,%.2f)-(%.2f,%.2f)\n"%(z,b[4],b[0],b[1],b[2],b[3]))
    f.write("\nRef,zone,x,y,width,height,rotation_deg\n")
    for ref,z,x,y,w,h,a in placed:
        f.write("%s,%s,%.2f,%.2f,%.2f,%.2f,%d\n"%(ref,z,x,y,w,h,a))
print("WROTE",OUT,"functional-zone placements",len(placed)+1)
