#!/usr/bin/env python3
"""Generate provisional native KiCad placement for the four-slot MAINBOARD.
Fabrication intent is SINGLE-SIDED: F.Cu only; B.Cu must remain unused.
All crossovers require documented insulated THT wire links; no routing/fab release implied.
"""
import csv, os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"MAINBOARD_PAD_NETLIST_R0.1.csv")
OUT=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb")
BOARD_W,BOARD_H=252.0,140.0

def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
padnets={}
for r in rows:
    padnets.setdefault(r["Ref"],{})[r["Pad"]]=r["Net"]

board=pcbnew.BOARD()
board.SetFileName(OUT)
# Provisional 100 x 140 mm outline from the coordinated-layout checkpoint.
pts=[(0,0),(BOARD_W,0),(BOARD_W,BOARD_H),(0,BOARD_H)]
for a,b in zip(pts,pts[1:]+pts[:1]):
    edge=pcbnew.PCB_SHAPE()
    edge.SetShape(pcbnew.SHAPE_T_SEGMENT)
    edge.SetStart(v2(*a)); edge.SetEnd(v2(*b))
    edge.SetLayer(pcbnew.Edge_Cuts); edge.SetWidth(mm(0.05))
    board.Add(edge)

nets=sorted({n for m in padnets.values() for n in m.values() if n not in ("NC","")})
net_objects={}
for name in nets:
    n=pcbnew.NETINFO_ITEM(board,name); board.Add(n); net_objects[name]=n

def load_fp(fp_id):
    lib,name=fp_id.split(":",1)
    if lib=="Cabinet_Simulator_Placeholders":
        libpath=os.path.join(ROOT,"footprints","Cabinet_Simulator_Placeholders.pretty")
    else:
        libpath=os.path.join("/usr/share/kicad/footprints",lib+".pretty")
    if not os.path.isdir(libpath):
        raise RuntimeError("Footprint library missing: "+libpath)
    fp=pcbnew.FootprintLoad(libpath,name)
    if fp is None:
        raise RuntimeError("Footprint missing: "+fp_id)
    return fp

def add_component(ref,value,fp_id,x,y,angle=0):
    fp=load_fp(fp_id)
    fp.SetReference(ref); fp.SetValue(value)
    # Keep identifiers in the assembly/layout layer, not on copper-transfer silkscreen.
    fp.Reference().SetLayer(pcbnew.F_Fab)
    fp.Value().SetVisible(False)
    # Move footprint outlines/courtyard-like silk artwork to F.Fab.
    # F.SilkS is deliberately blank for copper-transfer fabrication.
    for graphic in fp.GraphicalItems():
        if graphic.GetLayer()==pcbnew.F_SilkS:
            graphic.SetLayer(pcbnew.F_Fab)
    if angle: fp.SetOrientationDegrees(angle)
    mapping=padnets.get(ref,{})
    for pad in fp.Pads():
        net=mapping.get(pad.GetNumber())
        if net and net not in ("NC","") and net in net_objects:
            pad.SetNet(net_objects[net])
    bb=fp.GetBoundingBox(False,False)
    # x,y are intended footprint bounding-box centre coordinates.
    px=pcbnew.ToMM(bb.GetX()); py=pcbnew.ToMM(bb.GetY())
    w=pcbnew.ToMM(bb.GetWidth()); h=pcbnew.ToMM(bb.GetHeight())
    fp.SetPosition(v2(x-w/2-px,y-h/2-py))
    board.Add(fp)
    return (ref,x,y,w,h,angle)

placed=[]
# Four identical 805 16P sockets on ONE straight card-bank line.
# 64 mm centre pitch accommodates a 58 mm daughtercard plus 6 mm nominal gap.
# All sockets share the same insertion/mating datum (Y=125 mm) and orientation.
slot_x=[30.0,94.0,158.0,222.0]
SLOT_LINE_Y=125.0
for slot,x in enumerate(slot_x,1):
    placed.append(add_component(f"J_SLOT{slot}","805 16P PLACEHOLDER",
        "Cabinet_Simulator_Placeholders:HONGQIWEI_805_16P_PLACEHOLDER",x,SLOT_LINE_Y))

# Power, panel and selector harness connectors remain provisional THT footprints.
placed.append(add_component("J_PWR","3P 5.08 TERMINAL PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:TB_3P_5.08_PLACEHOLDER",12.0,12.0))
placed.append(add_component("J_INPUT","INPUT JACK HARNESS PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:HEADER_1X02_2.54_PLACEHOLDER",12.0,32.0))
placed.append(add_component("J_OUTPUT","OUTPUT JACK HARNESS PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:HEADER_1X02_2.54_PLACEHOLDER",12.0,42.0))
placed.append(add_component("J_SEL","2P8T SELECTOR HARNESS PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:HEADER_1X18_2.54_PLACEHOLDER",88.0,70.0))

# Central input buffer and local bias/rail components.
placed.append(add_component("U6","TLE2071AIP",
    "Package_DIP:DIP-8_W7.62mm",12.0,70.0))
placed.append(add_component("R1","1M",
    "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",27.0,70.0))
placed.append(add_component("C1","100n",
    "Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm",12.0,91.0))
placed.append(add_component("C2","100n",
    "Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm",19.0,91.0))
placed.append(add_component("C3","10u/25V",
    "Capacitor_THT:CP_Radial_D5.0mm_P2.00mm",12.0,23.0))
placed.append(add_component("C4","10u/25V",
    "Capacitor_THT:CP_Radial_D5.0mm_P2.00mm",19.0,23.0))

# Accessible THT service test points for rails, reference and signal I/O.
for ref,net,x,y in [
    ("TP1","+12V",88.0,10.0),("TP2","PWR_0V",88.0,18.0),
    ("TP3","-12V",88.0,26.0),("TP4","AGND",88.0,34.0),
    ("TP5","BUFFER_OUT",88.0,104.0),("TP6","OUTPUT",88.0,114.0)
]:
    placed.append(add_component(ref,net,
        "Cabinet_Simulator_Placeholders:TESTPOINT_1P_THT_PLACEHOLDER",x,y))


setup=board.GetDesignSettings()
setup.SetCopperLayerCount(2)  # KiCad internal stack minimum; use F.Cu only for single-sided fabrication.
setup.SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)

report=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt")
with open(report,"w",encoding="utf-8") as f:
    f.write("MAINBOARD four-slot provisional KiCad placement R0.1\n")
    f.write("Outline: 252 x 140 mm (provisional widened backplane for four-card inline bank; chassis envelope still requires verification).\n")
    f.write("Footprints placed: %d. Tracks: 0. Vias: 0.\n"%len(placed))
    f.write("Four HONGQIWEI 805 16P footprints use TYPE-A THT placeholder geometry: 3.96 mm contact pitch, 5.04 mm opposing-row spacing, 1.5 mm drills, 2.2 mm pads, 53 x 8.7 mm body. All socket centres share Y=125.00 mm and are spaced 64.00 mm along X (58 mm card width + 6 mm nominal gap).\n")
    f.write("All four card-edge sockets now lie on one straight line with identical orientation and mating datum. The 252 x 140 mm outline is provisional, not a chassis-frozen size. Verify socket dimensions, actual connector pin numbering, board thickness and insertion geometry against the physical part before fabrication. Connector-facing copper remains intentionally unrouted.\n")
    f.write("J_PWR, J_INPUT, J_OUTPUT and J_SEL are generic THT harness/terminal placeholders, not selected order codes.\n")
    f.write("U6 is TLE2071AIP; Pole 1 common is BUFFER_OUT; Pole 2 common is OUTPUT.\n")
    f.write("Slot-specific input/output nets are isolated by the 2P8T selector map.\n")
    f.write("No copper routing, ERC, or fabrication release is included. Do not fabricate.\n\n")
    for ref,x,y,w,h,a in placed:
        f.write("%s centre=(%.2f,%.2f) bbox=(%.2f,%.2f) rot=%d\n"%(ref,x,y,w,h,a))
print("WROTE",OUT,"footprints",len(placed),"nets",len(nets))
