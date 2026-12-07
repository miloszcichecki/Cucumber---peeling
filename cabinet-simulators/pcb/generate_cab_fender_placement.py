#!/usr/bin/env python3
"""Generate the first native KiCad PCB placement from the controlled R0.7 manifest.
This deliberately creates an unrouted placement/ratsnest; it is NOT a fabrication release.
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

# Connector is a replaceable mechanical placeholder and is kept at the lower edge.
ordered=[]
for row in rows:
    if row["Ref"]!="J1":
        ordered.append(row)
# place ICs and decoupling near their supply group, then passives; pack by footprint bounding boxes.
priority=lambda r: (0 if r["Ref"].startswith("U") else 1 if r["Ref"].startswith("C") and r["Ref"] in {"C27","C28","C29","C30","C31","C32","C33","C34","C35","C36","C37","C38"} else 2, r["Ref"])
ordered.sort(key=priority)

# Deterministic shelf pack. Footprints are rotated when this materially reduces width.
x=3.0; y=TOP_KEEP+1.5; shelf_h=0.0
placed=[]
for row in ordered:
    fp=load_footprint(row["Footprint"])
    fp.SetReference(row["Ref"]); fp.SetValue(row["Value"])
    assign_nets(fp,parse_pinmap(row))
    w,h=get_bbox(fp)
    # Choose compact orientation; keep DIP14 horizontal for readability and access.
    if not row["Ref"].startswith("U") and h>w:
        fp.SetOrientationDegrees(90)
        w,h=h,w
    if x+w+GAP > BOARD_W-2.0:
        x=3.0; y += shelf_h+GAP; shelf_h=0.0
    if y+h+GAP > BOARD_H-1.0:
        raise RuntimeError("Placement overflow at "+row["Ref"]+" (x=%.1f y=%.1f w=%.1f h=%.1f)"%(x,y,w,h))
    fp.SetPosition(v2(x+w/2,y+h/2))
    board.Add(fp)
    placed.append((row["Ref"],x,y,w,h))
    x += w+GAP
    shelf_h=max(shelf_h,h)

# Interface is kept as a mechanically isolated placeholder at the bottom centre.
row=next(r for r in rows if r["Ref"]=="J1")
j=load_footprint(row["Footprint"])
j.SetReference("J1"); j.SetValue(row["Value"])
assign_nets(j,parse_pinmap(row))
# Temporary 2x8 header is rotated parallel to the lower board edge; it is NOT the 805 socket footprint.
j.SetOrientationDegrees(90)
j.SetPosition(v2(BOARD_W/2,BOARD_H-3.0))
board.Add(j)

# Single-layer design intent; no copper tracks are fabricated by this placement generator.
setup=board.GetDesignSettings()
setup.SetCopperLayerCount(2)  # KiCad minimum physical stack; only F.Cu is intended to be routed.
setup.SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)
with open(os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt"),"w",encoding="utf-8") as f:
    f.write("CAB-FENDER R0.7 first native KiCad placement\n")
    f.write("Board outline: 120 x 58 mm; top 5 mm retention band reserved.\n")
    f.write("Components placed: %d / %d (J1 temporary placeholder placed separately).\n"%(len(placed),len(rows)))
    f.write("Tracks: 0. This is placement + assigned pad-net data only, not a routed PCB.\n")
    f.write("DRC: not passed / not run as a release check. Do not fabricate.\n\n")
    for ref,x0,y0,w0,h0 in placed: f.write("%s %.2f %.2f %.2f %.2f\n"%(ref,x0,y0,w0,h0))
print("WROTE",OUT,"components",len(placed)+1)

# CI validation: KiCad package is expected to provide the pcbnew Python module.
