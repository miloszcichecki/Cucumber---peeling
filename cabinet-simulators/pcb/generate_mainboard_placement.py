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
BOARD_W,BOARD_H=140.0,170.0

def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))

with open(MANIFEST,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
padnets={}
for r in rows:
    padnets.setdefault(r["Ref"],{})[r["Pad"]]=r["Net"]

board=pcbnew.BOARD()
board.SetFileName(OUT)
# Compact 140 x 170 mm candidate outline using the agreed card pitch and orientation.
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
# Four 805 sockets serve four vertical cards parallel to the enclosure side walls.
# Card-laminate face clearance = 25.0 mm; PCB thickness = 1.6 mm.
# Therefore card/socket centreline pitch = 25.0 + 0.8 + 0.8 = 26.6 mm.
# The connector's 53 mm long axis follows each card's lower edge (board Y axis),
# so the footprint is rotated 90 degrees; the four card planes are spaced on X.
# The four axes span 79.8 mm from slot 1 to slot 4.
slot_x=[24.0,50.6,77.2,103.8]
SLOT_LINE_Y=137.0
for slot,x in enumerate(slot_x,1):
    placed.append(add_component(f"J_SLOT{slot}","805 16P PLACEHOLDER",
        "Cabinet_Simulator_Placeholders:HONGQIWEI_805_16P_PLACEHOLDER",x,SLOT_LINE_Y,90))

# Power, panel and selector harness connectors remain provisional THT footprints.
placed.append(add_component("J_PWR","3P 5.08 TERMINAL PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:TB_3P_5.08_PLACEHOLDER",12.0,12.0))
placed.append(add_component("J_INPUT","INPUT JACK HARNESS PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:HEADER_1X02_2.54_PLACEHOLDER",12.0,32.0))
placed.append(add_component("J_OUTPUT","OUTPUT JACK HARNESS PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:HEADER_1X02_2.54_PLACEHOLDER",12.0,42.0))
placed.append(add_component("J_SEL","1P8T OUTPUT SELECTOR HARNESS PLACEHOLDER",
    "Cabinet_Simulator_Placeholders:HEADER_1X09_2.54_PLACEHOLDER",88.0,70.0))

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
setup.SetCopperLayerCount(2)  # KiCad requires a 2-layer native stack; only F.Cu copper objects are permitted.
setup.SetBoardThickness(mm(1.6))
pcbnew.SaveBoard(OUT,board)

report=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt")
with open(report,"w",encoding="utf-8") as f:
    f.write("MAINBOARD four-slot provisional KiCad placement R0.1\n")
    f.write("Outline: 140 x 170 mm compact candidate (within preferred 140 x 170 mm envelope; chassis mounting holes/edge margins still require verification).\n")
    f.write("Footprints placed: %d. Tracks: 0. Vias: 0.\n"%len(placed))
    f.write("Four HONGQIWEI 805 16P footprints use provisional TYPE-A THT geometry: 3.96 mm contact pitch, 5.04 mm opposing-row spacing, 1.5 mm drills, 2.2 mm pads, 53 x 8.7 mm body. Footprints rotated 90 degrees: 53 mm axis follows each card lower edge along Y; socket axes are X=24.00/50.60/77.20/103.80 mm at Y=137.00 mm, giving 26.60 mm centreline pitch and 79.80 mm first-to-fourth span. With 1.6 mm cards, this yields 25.00 mm free laminate-face clearance.\n")
    f.write("All four card-edge sockets lie on one straight line with identical orientation and mating datum. This is a compact placement candidate, not a chassis-frozen or fabrication-ready board. Verify the actual socket dimensions, contact numbering, board thickness, insertion depth, edge clearances and chassis mounting geometry against the delivered parts before fabrication. Connector-facing copper remains intentionally unrouted.\n")
    f.write("J_PWR, J_INPUT, J_OUTPUT and J_SEL are generic THT harness/terminal placeholders, not selected order codes.\n")
    f.write("U6 is TLE2071AIP; Pole 1 common is BUFFER_OUT; Pole 2 common is OUTPUT.\n")
    f.write("BUFFER_OUT fans to all eight module inputs; J_SEL is a 1P8T output-only selector (throws 1-8, common 9).\n")
    f.write("F.Cu-only copper routing intent; B.Cu contains no tracks/zones and no vias are allowed. Not a fabrication release.\n\n")
    for ref,x,y,w,h,a in placed:
        f.write("%s centre=(%.2f,%.2f) bbox=(%.2f,%.2f) rot=%d\n"%(ref,x,y,w,h,a))
print("WROTE",OUT,"footprints",len(placed),"nets",len(nets))
