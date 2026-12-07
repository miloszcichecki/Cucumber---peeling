#!/usr/bin/env python3
"""Independent Twin/Bassman physical-lane candidate; does not overwrite the baseline board."""
import csv, os, re
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv")
OUT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_ZONED_CANDIDATE_R0.1.kicad_pcb")
REPORT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_ZONED_CANDIDATE_REPORT_R0.1.txt")
BOARD_W,BOARD_H=58.0,175.0
GAP=0.45
EPS=1e-6

def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))

board=pcbnew.BOARD()
board.SetFileName(OUT)
outline=[(0,0),(BOARD_W,0),(BOARD_W,BOARD_H),(0,BOARD_H)]
for a,b in zip(outline,outline[1:]+outline[:1]):
    edge=pcbnew.PCB_SHAPE()
    edge.SetShape(pcbnew.SHAPE_T_SEGMENT)
    edge.SetStart(v2(*a)); edge.SetEnd(v2(*b))
    edge.SetLayer(pcbnew.Edge_Cuts); edge.SetWidth(mm(0.05))
    board.Add(edge)

nets={}
for row in rows:
    for net in re.findall(r"\d+=([A-Za-z0-9_+\-]+)",row["PinNetMap"]):
        if net!="NC": nets.setdefault(net,None)
for net in ("+12V","-12V","PWR_0V","AGND","IN_TWIN","TW_JACK","IN_BASS","BASS_JACK"):
    nets.setdefault(net,None)
for name in sorted(nets):
    obj=pcbnew.NETINFO_ITEM(board,name); board.Add(obj); nets[name]=obj

def load_fp(row):
    lib,name=row["Footprint"].split(":",1)
    path=(os.path.join(ROOT,"footprints",lib+".pretty") if lib=="Cabinet_Simulator_Placeholders" else os.path.join("/usr/share/kicad/footprints",lib+".pretty"))
    if not os.path.isdir(path): raise RuntimeError("Missing KiCad footprint library "+path)
    fp=pcbnew.FootprintLoad(path,name)
    if fp is None: raise RuntimeError("Missing footprint "+row["Footprint"])
    fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
    fp.Reference().SetLayer(pcbnew.F_Fab); fp.Value().SetVisible(False)
    for g in fp.GraphicalItems():
        if g.GetLayer()==pcbnew.F_SilkS: g.SetLayer(pcbnew.F_Fab)
    pinmap={p:n for p,n in re.findall(r"(\d+)=([A-Za-z0-9_+\-]+)",row["PinNetMap"]) if n!="NC"}
    for pad in fp.Pads():
        if pad.GetNumber() in pinmap and pinmap[pad.GetNumber()] in nets:
            pad.SetNet(nets[pinmap[pad.GetNumber()]])
    return fp

def bbox(fp):
    b=fp.GetBoundingBox(False,False)
    return (pcbnew.ToMM(b.GetX()),pcbnew.ToMM(b.GetY()),
            pcbnew.ToMM(b.GetWidth()),pcbnew.ToMM(b.GetHeight()))

def put_center(fp,x,y,angle=0):
    if angle: fp.SetOrientationDegrees(angle)
    bx,by,w,h=bbox(fp)
    fp.SetPosition(v2(x-w/2-bx,y-h/2-by))
    board.Add(fp)
    bx,by,w,h=bbox(fp)
    return (bx,by,w,h)

def prune(rects):
    rects=[r for r in rects if r[2]>0.05 and r[3]>0.05]
    out=[]
    for i,a in enumerate(rects):
        ax,ay,aw,ah=a
        if any(i!=j and ax>=b[0]-EPS and ay>=b[1]-EPS and
               ax+aw<=b[0]+b[2]+EPS and ay+ah<=b[1]+b[3]+EPS
               for j,b in enumerate(rects)):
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

def module_of(row):
    ref,src=row["Ref"],row["SourceRef"]
    if ref=="U3" or src in ("DECOUPLE_U3_POS","DECOUPLE_U3_NEG","BULK_POS","BULK_NEG","GROUND_STAR"):
        return "SHARED_BOUNDARY"
    if ref in ("U1","U2") or src.startswith(("R_TW","C_TW","R_T1_","R_T2_","R_T3_","R_T4_","C_T1_","C_T2_","C_T3_","C_T4_","DECOUPLE_U1_","DECOUPLE_U2_")):
        return "TWIN"
    if ref in ("U4","U5") or src.startswith(("R_B","C_B","DECOUPLE_U4_","DECOUPLE_U5_")):
        return "BASSMAN"
    if ref=="J1": return "INTERFACE"
    raise RuntimeError("Unassigned physical module: "+ref+" SourceRef="+src)

byref={r["Ref"]:r for r in rows}
assigned={r["Ref"]:module_of(r) for r in rows}
if len(assigned)!=len(rows) or len(set(assigned))!=len(rows):
    raise RuntimeError("Each manifest reference must be assigned exactly once")

# Place the future card-edge placeholder first; its real mating geometry remains OPEN.
jrow=byref["J1"]; j=load_fp(jrow)
j.SetOrientationDegrees(0)
jbox=bbox(j); jw,jh=jbox[2],jbox[3]
j.SetPosition(v2(BOARD_W/2,BOARD_H))\nboard.Add(j)\njbox=bbox(j)
j_top=jbox[1]
# Preserve a real clearance above the connector; no component may enter its envelope.
lane_y0=7.0
lane_y1=min(165.0,j_top-1.0)
if lane_y1-lane_y0<80:
    raise RuntimeError("J1 placeholder leaves insufficient usable placement height: %.2f mm"%(lane_y1-lane_y0))

# Two complete modules occupy separate full-width bands. This avoids
# fragmenting the narrow side-by-side lanes and keeps all Twin/Bassman parts
# physically segregated. U3 is the single package on their shared boundary.
zones={
 "TWIN":{"free":[(2.5,5.0,53.0,60.0)]},
 "BASSMAN":{"free":[(2.5,78.0,53.0,60.0)]}
}
placed=[]

def fixed(ref,x,y,angle=0,zone=None):
    fp=load_fp(byref[ref]); box=put_center(fp,x,y,angle)
    placed.append((ref,assigned[ref],x,y,box[2],box[3],angle))
    if zone:
        bx,by,w,h=box
        zones[zone]["free"]=split(zones[zone]["free"],(bx-GAP/2,by-GAP/2,w+GAP,h+GAP))
    return box

# Sequential IC backbone in each independent band. DIP packages are kept
# vertical; Twin signal order is U1 -> U2 -> U3, Bassman is U3 -> U4 -> U5.
fixed("U1",15.0,15.0,0,"TWIN")
fixed("U2",43.0,50.0,0,"TWIN")
fixed("U4",15.0,93.0,0,"BASSMAN")
fixed("U5",43.0,126.0,0,"BASSMAN")
fixed("U3",29.0,71.0,90,None)  # one physical DIP14 at the Twin/Bassman boundary

# U3's separate bypass capacitors sit immediately on their respective sides.
fixed("C31",29.0,64.0,0,"TWIN")
fixed("C32",29.0,78.0,0,"BASSMAN")

# Shared bulk supply and single-point AGND/PWR_0V link sit in a dedicated
# power strip below the unverified J1 interface, outside both signal bands.
fixed("C37",10.0,145.0,0,None)
fixed("C38",48.0,145.0,0,None)
fixed("R68",29.0,145.0,0,None)

items={"TWIN":[],"BASSMAN":[]}
for row in rows:
    mod=assigned[row["Ref"]]
    if mod in items and row["Ref"] not in ("U1","U2","U4","U5"):
        items[mod].append((row,load_fp(row)))

for mod in ("TWIN","BASSMAN"):
    free=zones[mod]["free"]
    # Deterministic orientation-aware MaxRects BSSF. The large full-width
    # band gives each complete module its own packing space; no cross-borrow.
    # Keep the controlled manifest's circuit-stage order (input/HP,
    # active filters, summer, LP, output, then local bypass parts). Sorting
    # globally by passive type would scatter each stage across the band.
    group=items[mod]
    for row,fp in group:
        _,_,w0,h0=bbox(fp)
        is_ic=row["Ref"].startswith("U")
        orientations=[(w0,h0,0)]
        # Keep long axial resistors horizontal: their 12.31 x 3.05 mm
        # footprint packs efficiently in short rows and avoids tall vertical
        # columns that fragment the limited module-band height. Capacitors
        # may rotate to fill the remaining gaps.
        if not is_ic and not row["Ref"].startswith("R") and abs(w0-h0)>0.1:
            orientations.append((h0,w0,90))
        best=None
        for fx,fy,fw,fh in free:
            for w,h,angle in orientations:
                pw,ph=w+GAP,h+GAP
                if pw<=fw+EPS and ph<=fh+EPS:
                    lh,lw=abs(fh-ph),abs(fw-pw)
                    score=(min(lw,lh),max(lw,lh),fy,fx)
                    if best is None or score<best[0]:
                        best=(score,fx,fy,w,h,angle,pw,ph)
        if best is None:
            raise RuntimeError("%s independent band overflow at %s (%.2f x %.2f mm); fixed 58 x 175 mm outline retained"%(mod,row["Ref"],w0,h0))
        _,fx,fy,w,h,angle,pw,ph=best
        if angle: fp.SetOrientationDegrees(angle)
        bx,by,_,_=bbox(fp)
        target_x=fx+GAP/2; target_y=fy+GAP/2
        fp.SetPosition(v2(target_x-bx,target_y-by))
        board.Add(fp)
        placed.append((row["Ref"],mod,target_x,target_y,w,h,angle))
        free=split(free,(fx,fy,pw,ph))
    zones[mod]["free"]=free

# Check every footprint bounding box against the fixed board envelope and J1.
all_boxes=[]
for fp in board.GetFootprints():
    bx,by,w,h=bbox(fp)
    ref=fp.GetReference()
    if bx<0.5 or by<0.5 or bx+w>BOARD_W-0.5 or by+h>BOARD_H-0.5:
        raise RuntimeError("Footprint outside board edge: "+ref)
    all_boxes.append((ref,bx,by,w,h))
for i,a in enumerate(all_boxes):
    for b in all_boxes[i+1:]:
        if a[1]<b[1]+b[3]-0.05 and a[1]+a[3]>b[1]+0.05 and a[2]<b[2]+b[4]-0.05 and a[2]+a[4]>b[2]+0.05:
            # KiCad DRC remains authoritative for exact courtyard/pad clearance;
            # this guard catches gross body-box overlaps only.
            raise RuntimeError("Component body overlap: %s / %s"%(a[0],b[0]))

setup=board.GetDesignSettings()
setup.SetCopperLayerCount(1)
setup.SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)

with open(REPORT,"w",encoding="utf-8") as f:
    f.write("CAB-FENDER R0.7 INDEPENDENT MODULE-LANE CANDIDATE\n")
    f.write("Outline fixed at 58 x 175 mm; width/height-axis 58 mm unchanged, added 55 mm depth; top 5 mm retention band reserved.\n")
    f.write("Twin band: x=2.5..55.5 mm, y=5..65 mm; Bassman band: x=2.5..55.5 mm, y=78..138 mm.\n")
    f.write("U3: one physical DIP14 at y=71 mm boundary, rotated so Twin and Bassman pin banks face their own module bands.\n")
    f.write("J1 remains an unverified 2x8 placeholder; its full body envelope is reserved.\n")
    f.write("Shared nets only: +12V, -12V, PWR_0V, AGND. Signal paths remain disjoint.\n")
    f.write("Placed references: %d / %d; F.Cu tracks: 0; vias: 0.\n"%(len(placed)+1,len(rows)))
    f.write("Single-sided F.Cu only: one copper layer, no B.Cu tracks/zones, no vias. This is a placement candidate only; DRC and routing are separate gates. Do not fabricate.\n\n")
    for ref,mod,x,y,w,h,angle in placed:
        f.write("%s [%s] center=(%.2f,%.2f) bbox=(%.2f,%.2f) rot=%d\n"%(ref,mod,x,y,w,h,angle))
print("WROTE",OUT,"components",len(placed)+1,"Twin",len(items["TWIN"])+2,"Bassman",len(items["BASSMAN"])+2)
