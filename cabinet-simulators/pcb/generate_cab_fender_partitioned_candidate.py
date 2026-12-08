#!/usr/bin/env python3
"""Generate the active 58 x 175 mm CAB-FENDER two-column KiCad placement."""
import csv, os, re
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv")
OUT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
REPORT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt")
BOARD_W,BOARD_H=58.0,175.0
GAP=0.45
EPS=1e-6

def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))

board=pcbnew.BOARD()
board.SetFileName(OUT)
board.GetDesignSettings().SetCopperLayerCount(2)  # KiCad native minimum; only F.Cu copper objects are permitted.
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
j.SetPosition(v2(BOARD_W/2,BOARD_H))
board.Add(j)
jbox=bbox(j)
j_top=jbox[1]
# Preserve a real clearance above the connector; no component may enter its envelope.
lane_y0=7.0
lane_y1=min(165.0,j_top-1.0)
if lane_y1-lane_y0<80:
    raise RuntimeError("J1 placeholder leaves insufficient usable placement height: %.2f mm"%(lane_y1-lane_y0))

# Two complete modules occupy side-by-side columns on the same 58 x 175 mm card.
# Twin uses the left column; Bassman uses the right column. Both run along
# the card depth so neither module is forced into a short, stacked half-board.
# A narrow central seam is reserved for the shared U3 package and its bypass pair.
COL_Y0=7.0
COL_Y1=140.0
zones={
 "TWIN":{"free":[(2.5,COL_Y0,22.5,COL_Y1-COL_Y0)]},
 "BASSMAN":{"free":[(33.0,COL_Y0,22.5,COL_Y1-COL_Y0)]}
}
placed=[]

def fixed(ref,x,y,angle=0,zone=None):
    fp=load_fp(byref[ref]); box=put_center(fp,x,y,angle)
    placed.append((ref,assigned[ref],x,y,box[2],box[3],angle))
    if zone:
        bx,by,w,h=box
        zones[zone]["free"]=split(zones[zone]["free"],(bx-GAP/2,by-GAP/2,w+GAP,h+GAP))
    return box

# Main ICs anchor each signal-flow column. U3 is the shared boundary package.
fixed("U1",15.0,17.0,0,"TWIN")
fixed("U2",15.0,76.0,0,"TWIN")
fixed("U4",43.0,17.0,0,"BASSMAN")
fixed("U5",43.0,76.0,0,"BASSMAN")
u3_box=fixed("U3",29.0,96.0,0,None)

# Reserve the shared U3 package envelope inside both adjacent module columns.
# The DIP14 body is 9.78 mm wide, slightly wider than the nominal 8 mm seam;
# keep a real clearance moat rather than allowing neighbouring passives below it.
bx,by,uw,uh=u3_box
for mod in ("TWIN","BASSMAN"):
    zones[mod]["free"]=split(zones[mod]["free"],(bx-GAP/2,by-GAP/2,uw+GAP,uh+GAP))

# U3's Twin/Bassman bypass capacitors are placed just outside the package body.
fixed("C31",20.0,96.0,0,"TWIN")
fixed("C32",38.0,96.0,0,"BASSMAN")

# Shared supply bulk and the single-point ground link occupy the tail of the card.
fixed("C37",10.0,151.0,0,None)
fixed("C38",48.0,151.0,0,None)
fixed("R68",29.0,151.0,0,None)

items={"TWIN":[],"BASSMAN":[]}
for row in rows:
    mod=assigned[row["Ref"]]
    if mod in items and row["Ref"] not in ("U1","U2","U4","U5"):
        items[mod].append((row,load_fp(row)))

for mod in ("TWIN","BASSMAN"):
    free=zones[mod]["free"]
    # Deterministic orientation-aware MaxRects BSSF. The controlled manifest
    # order is retained within each independent module column.
    for row,fp in items[mod]:
        _,_,w0,h0=bbox(fp)
        is_ic=row["Ref"].startswith("U")
        orientations=[(w0,h0,0)]
        # Any passive may rotate 90 degrees when it improves packing; electrical pad numbering is preserved by KiCad.
        if not is_ic and abs(w0-h0)>0.1:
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
            raise RuntimeError("%s column overflow at %s (%.2f x %.2f mm); 58 x 175 mm two-column envelope retained"%(mod,row["Ref"],w0,h0))
        _,fx,fy,w,h,angle,pw,ph=best
        if angle: fp.SetOrientationDegrees(angle)
        bx,by,_,_=bbox(fp)
        target_x=fx+GAP/2; target_y=fy+GAP/2
        fp.SetPosition(v2(target_x-bx,target_y-by))
        board.Add(fp)
        placed.append((row["Ref"],mod,target_x+w/2,target_y+h/2,w,h,angle))
        free=split(free,(fx,fy,pw,ph))
    zones[mod]["free"]=free

# Check every footprint bounding box against the fixed board envelope and J1.
all_boxes=[]
for fp in board.GetFootprints():
    bx,by,w,h=bbox(fp)
    ref=fp.GetReference()
    if ref=="J1":
        # Intentional edge-finger placeholder: copper pads terminate exactly at
        # the card edge. KiCad edge-clearance DRC hits on J1 are expected until
        # the mating connector/chamfer geometry is mechanically released.
        outside=(bx<0.5 or bx+w>BOARD_W-0.5 or by<0.5 or by>BOARD_H+EPS)
    else:
        outside=(bx<0.5 or by<0.5 or bx+w>BOARD_W-0.5 or by+h>BOARD_H-0.5)
    if outside:
        raise RuntimeError("Footprint outside board edge: "+ref)
    all_boxes.append((ref,bx,by,w,h))
for i,a in enumerate(all_boxes):
    for b in all_boxes[i+1:]:
        if a[1]<b[1]+b[3]-0.05 and a[1]+a[3]>b[1]+0.05 and a[2]<b[2]+b[4]-0.05 and a[2]+a[4]>b[2]+0.05:
            # KiCad DRC remains authoritative for exact courtyard/pad clearance;
            # this guard catches gross body-box overlaps only.
            raise RuntimeError("Component body overlap: %s / %s"%(a[0],b[0]))

setup=board.GetDesignSettings()
setup.SetCopperLayerCount(2)
setup.SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)

with open(REPORT,"w",encoding="utf-8") as f:
    f.write("CAB-FENDER R0.7 TWO-COLUMN MAIN PLACEMENT\n")
    f.write("Board outline: 58 x 175 mm. J1 edge datum at y=175 mm; component keepout above y=165 mm.\n")
    f.write("Twin column: x=2.5..25.0 mm, y=7..140 mm. Bassman column: x=33.0..55.5 mm, y=7..140 mm.\n")
    f.write("Central 8 mm nominal seam; U3 DIP14 is 9.78 mm wide with a 0.45 mm local clearance moat into both columns; C31/C32 sit on their respective sides.\n")
    f.write("Shared supply parts C37/C38/R68 occupy the lower common power strip.\n")
    f.write("J1 is one row of eight F.Cu edge fingers. It mates to pins 1-8 of ONE spring row in the 2x8 MAINBOARD socket; the opposite spring row (pins 9-16) is intentionally unused because the daughtercard has no copper on its reverse face. Verify actual spring-row numbering and edge-contact mechanics against the purchased connector before fabrication.\n")
    f.write("Shared nets only: +12V, -12V, PWR_0V, AGND. Twin and Bassman signal paths remain disjoint.\n")
    f.write("Placed references: %d / %d; F.Cu tracks: 0; vias: 0.\n"%(len(placed)+1,len(rows)))
    f.write("F.Cu-only copper routing intent; no B.Cu tracks/zones or vias. Placement is not a fabrication release.\n\n")
    for ref,mod,x,y,w,h,angle in placed:
        f.write("%s [%s] center=(%.2f,%.2f) bbox=(%.2f,%.2f) rot=%d\n"%(ref,mod,x,y,w,h,angle))
print("WROTE",OUT,"components",len(placed)+1,"Twin",len(items["TWIN"])+2,"Bassman",len(items["BASSMAN"])+2)
