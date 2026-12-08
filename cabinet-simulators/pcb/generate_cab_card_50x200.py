#!/usr/bin/env python3
"""Generate the 50 x 200 mm CAB-FENDER two-module placement candidate."""
import csv, os, re
from collections import Counter
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv")
OUT=os.path.join(ROOT,"CAB_CARD_50x200_PLACEMENT_CANDIDATE_R0.1.kicad_pcb")
REPORT=os.path.join(ROOT,"CAB_CARD_50x200_PLACEMENT_REPORT_R0.1.md")
BOARD_W,BOARD_L=50.0,200.0
GAP=0.80
EPS=1e-6
COMP_X0,COMP_X1=7.5,44.5
TWIN_Y0,TWIN_Y1=7.0,88.0
BASS_Y0,BASS_Y1=112.0,193.0

def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
if len(rows)!=112: raise RuntimeError(f"Expected 112 manifest rows, got {len(rows)}")
byref={r["Ref"]:r for r in rows}
if len(byref)!=len(rows): raise RuntimeError("Duplicate reference designators")

def module_of(row):
    ref=row["Ref"]
    if ref=="J1": return "INTERFACE"
    if ref=="U3": return "SHARED_BOUNDARY"
    if ref in ("R68","C31","C32","C37","C38"): return "SHARED_POWER"
    if ref in ("U1","U2") or (ref.startswith("R") and 1<=int(ref[1:])<=33) or (ref.startswith("C") and 1<=int(ref[1:])<=30): return "TWIN"
    if ref in ("U4","U5") or (ref.startswith("R") and 34<=int(ref[1:])<=67) or (ref.startswith("C") and 33<=int(ref[1:])<=36): return "BASSMAN"
    raise RuntimeError(f"Unassigned reference {ref}")
modules={r["Ref"]:module_of(r) for r in rows}

board=pcbnew.BOARD()
board.SetFileName(OUT)
setup=board.GetDesignSettings()
setup.SetCopperLayerCount(2)
setup.SetBoardThickness(mm(1.6))
outline=[(0,0),(BOARD_W,0),(BOARD_W,BOARD_L),(0,BOARD_L)]
for a,b in zip(outline,outline[1:]+outline[:1]):
    edge=pcbnew.PCB_SHAPE()
    edge.SetShape(pcbnew.SHAPE_T_SEGMENT)
    edge.SetStart(v2(*a)); edge.SetEnd(v2(*b))
    edge.SetLayer(pcbnew.Edge_Cuts); edge.SetWidth(mm(0.05))
    board.Add(edge)

nets={}
for row in rows:
    for pin,net in re.findall(r"(\d+)=([A-Za-z0-9_+\-]+)",row["PinNetMap"]):
        if net!="NC": nets.setdefault(net,None)
for name in sorted(nets):
    n=pcbnew.NETINFO_ITEM(board,name); board.Add(n); nets[name]=n

def load_fp(row):
    lib,name=row["Footprint"].split(":",1)
    libpath=(os.path.join(ROOT,"footprints",lib+".pretty") if lib=="Cabinet_Simulator_Placeholders" else os.path.join("/usr/share/kicad/footprints",lib+".pretty"))
    if not os.path.isdir(libpath): raise RuntimeError("Missing footprint library "+libpath)
    fp=pcbnew.FootprintLoad(libpath,name)
    if fp is None: raise RuntimeError("Missing footprint "+row["Footprint"])
    fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
    fp.Reference().SetLayer(pcbnew.F_Fab); fp.Value().SetVisible(False)
    for g in fp.GraphicalItems():
        if g.GetLayer()==pcbnew.F_SilkS: g.SetLayer(pcbnew.F_Fab)
    pinmap={p:n for p,n in re.findall(r"(\d+)=([A-Za-z0-9_+\-]+)",row["PinNetMap"]) if n!="NC"}
    for pad in fp.Pads():
        net=pinmap.get(pad.GetNumber())
        if net:
            if net not in nets: raise RuntimeError(f"Missing net {net} for {row['Ref']}.{pad.GetNumber()}")
            pad.SetNet(nets[net])
    return fp

def bbox(fp):
    b=fp.GetBoundingBox(False,False)
    return (pcbnew.ToMM(b.GetX()),pcbnew.ToMM(b.GetY()),pcbnew.ToMM(b.GetWidth()),pcbnew.ToMM(b.GetHeight()))

def place_center(fp,x,y,angle=0):
    if angle: fp.SetOrientationDegrees(angle)
    bx,by,w,h=bbox(fp)
    fp.SetPosition(v2(x-w/2-bx,y-h/2-by))
    board.Add(fp)
    return bbox(fp)

def prune(rects):
    rects=[r for r in rects if r[2]>0.05 and r[3]>0.05]
    out=[]
    for i,a in enumerate(rects):
        ax,ay,aw,ah=a
        if any(i!=j and ax>=b[0]-EPS and ay>=b[1]-EPS and ax+aw<=b[0]+b[2]+EPS and ay+ah<=b[1]+b[3]+EPS for j,b in enumerate(rects)):
            continue
        out.append(a)
    return out

def split(rects,used):
    ux,uy,uw,uh=used; ur,ub=ux+uw,uy+uh; out=[]
    for fx,fy,fw,fh in rects:
        fr,fb=fx+fw,fy+fh
        if ux>=fr-EPS or ur<=fx+EPS or uy>=fb-EPS or ub<=fy+EPS:
            out.append((fx,fy,fw,fh)); continue
        if ux>fx+EPS: out.append((fx,fy,ux-fx,fh))
        if ur<fr-EPS: out.append((ur,fy,fr-ur,fh))
        if uy>fy+EPS: out.append((fx,fy,fw,uy-fy))
        if ub<fb-EPS: out.append((fx,ub,fw,fb-ub))
    return prune(out)

def reserve(rects,box):
    x,y,w,h=box
    return split(rects,(x-GAP/2,y-GAP/2,w+GAP,h+GAP))

# The eight active edge contacts are on the X=0 insertion edge. Local pad row
# is rotated +90 degrees so its 3.96 mm pitch follows the 200 mm Y axis.
j1=load_fp(byref["J1"])
j1.SetOrientationDegrees(90)
j1.SetPosition(v2(0.0,BOARD_L/2))
board.Add(j1)

# Five DIP14 packages anchor the signal-flow blocks. U3 is the physical
# boundary package; its Twin and Bassman sections remain separate nets.
fixed={}
for ref,x,y in (("U1",26,25),("U2",26,70),("U3",26,100),("U4",26,130),("U5",26,175)):
    fixed[ref]=place_center(load_fp(byref[ref]),x,y)

# Shared power and U3 local bypass components are placed in the central band.
shared_positions={"C37":(12,92),"C38":(12,108),"R68":(12,100),"C31":(40.5,92),"C32":(40.5,108)}
for ref,(x,y) in shared_positions.items():
    fixed[ref]=place_center(load_fp(byref[ref]),x,y)

zones={
 "TWIN":[(COMP_X0,TWIN_Y0,COMP_X1-COMP_X0,TWIN_Y1-TWIN_Y0)],
 "BASSMAN":[(COMP_X0,BASS_Y0,COMP_X1-COMP_X0,BASS_Y1-BASS_Y0)]
}
for ref in ("U1","U2"): zones["TWIN"]=reserve(zones["TWIN"],fixed[ref])
for ref in ("U4","U5"): zones["BASSMAN"]=reserve(zones["BASSMAN"],fixed[ref])

placed=[]
for module in ("TWIN","BASSMAN"):
    items=[r for r in rows if modules[r["Ref"]]==module and r["Ref"] not in fixed]
    loaded=[(r,load_fp(r)) for r in items]
    loaded.sort(key=lambda q:(-(bbox(q[1])[2]*bbox(q[1])[3]),-max(bbox(q[1])[2:]),q[0]["Ref"]))
    free=zones[module]
    for row,fp in loaded:
        _,_,w0,h0=bbox(fp)
        orientations=[(w0,h0,0)]
        if abs(w0-h0)>0.1: orientations.append((h0,w0,90))
        best=None
        for fx,fy,fw,fh in free:
            for w,h,angle in orientations:
                pw,ph=w+GAP,h+GAP
                if pw<=fw+EPS and ph<=fh+EPS:
                    lw,lh=abs(fw-pw),abs(fh-ph)
                    score=(min(lw,lh),max(lw,lh),fy,fx)
                    if best is None or score<best[0]: best=(score,fx,fy,w,h,angle,pw,ph)
        if best is None:
            raise RuntimeError(f"{module} placement overflow at {row['Ref']} ({w0:.2f} x {h0:.2f} mm). No automatic dimension reduction or clearance relaxation permitted.")
        _,fx,fy,w,h,angle,pw,ph=best
        if angle: fp.SetOrientationDegrees(angle)
        bx,by,_,_=bbox(fp)
        tx,ty=fx+GAP/2,fy+GAP/2
        fp.SetPosition(v2(tx-bx,ty-by)); board.Add(fp)
        placed.append((row["Ref"],module,tx+w/2,ty+h/2,w,h,angle))
        free=split(free,(fx,fy,pw,ph))
    zones[module]=free

# Check body envelopes, insertion/retainer bands and all pairwise gross overlaps.
boxes=[]
for fp in board.GetFootprints():
    ref=fp.GetReference(); x,y,w,h=bbox(fp)
    if ref=="J1":
        if x < -EPS or x+w > 6.0+EPS or y < 80.0 or y+h > 120.0:
            raise RuntimeError(f"J1 outside its insertion-edge envelope: {bbox(fp)}")
    else:
        if x < COMP_X0-EPS or x+w > COMP_X1+EPS:
            raise RuntimeError(f"{ref} enters insertion or top-retainer keepout: {bbox(fp)}")
        if y < 5.0-EPS or y+h > 195.0+EPS:
            raise RuntimeError(f"{ref} outside longitudinal component envelope: {bbox(fp)}")
    boxes.append((ref,x,y,w,h))
for i,a in enumerate(boxes):
    for b in boxes[i+1:]:
        if a[1]<b[1]+b[3]-0.05 and a[1]+a[3]>b[1]+0.05 and a[2]<b[2]+b[4]-0.05 and a[2]+a[4]>b[2]+0.05:
            raise RuntimeError(f"Gross footprint bounding-box overlap: {a[0]} / {b[0]}")

pcbnew.SaveBoard(OUT,board)
counts=Counter(modules.values())
with open(REPORT,"w",encoding="utf-8") as f:
    f.write("# CAB-FENDER 50 × 200 mm placement candidate R0.1\n\n")
    f.write("- Card vertical height: **50.0 mm** (X axis).\n- Front-to-back length: **200.0 mm** (Y axis).\n- Nominal PCB thickness: 1.6 mm.\n")
    f.write("- Twin and Bassman are separate longitudinal modules; U3 is their shared physical DIP14 boundary package.\n")
    f.write("- J1: eight F.Cu edge-finger placeholders on X=0, centred at Y=100 mm, 3.96 mm pitch.\n")
    f.write("- Component envelope: X=7.5…44.5 mm; X=45…50 mm reserved for the common top retainer.\n")
    f.write(f"- Manifest: {len(rows)} references; placed: {len(board.GetFootprints())}; module allocation: {dict(counts)}.\n")
    f.write("- Copper tracks: 0; vias: 0; zones: 0. Placement/ratsnest only, not fabrication-ready.\n")
    f.write("- Exact HONGQIWEI 805 mating dimensions, finger finish/length, accepted PCB thickness, insertion depth and retention geometry still require physical sample verification.\n")
    f.write("- Gross body-box screening is not KiCad DRC or a full 3D assembly check. Unrouted pad connections are expected.\n\n")
    f.write("| Ref | Module | X centre | Y centre | Rotation |\n|---|---|---:|---:|---:|\n")
    for fp in sorted(board.GetFootprints(),key=lambda q:q.GetReference()):
        p=fp.GetPosition()
        f.write(f"| {fp.GetReference()} | {modules[fp.GetReference()]} | {pcbnew.ToMM(p.x):.2f} | {pcbnew.ToMM(p.y):.2f} | {fp.GetOrientationDegrees():.0f}° |\n")
print(f"WROTE {OUT}: {len(board.GetFootprints())} footprints, {len(nets)} nets")
