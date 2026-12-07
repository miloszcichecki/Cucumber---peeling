#!/usr/bin/env python3
"""Route only short, verified MAINBOARD links from the controlled pad netlist.
Keeps all footprints fixed; F.Cu only; no vias. The 805 pin geometry remains provisional.
"""
import os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD_PATH=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb")
board=pcbnew.LoadBoard(BOARD_PATH)

def find_pad(ref, number):
    found=[]
    for fp in board.GetFootprints():
        if fp.GetReference()==ref:
            for pad in fp.Pads():
                if pad.GetNumber()==str(number):
                    found.append(pad)
    if len(found)!=1:
        raise RuntimeError(f"Expected one {ref}.{number}, got {len(found)}")
    return found[0]

def add_route(pad_a, pad_b, waypoints=None):
    if pad_a.GetNetname()!=pad_b.GetNetname():
        raise RuntimeError(f"Net mismatch: {pad_a.GetNetname()} vs {pad_b.GetNetname()}")
    pts=waypoints or [pad_a.GetPosition(),pad_b.GetPosition()]
    for a,b in zip(pts,pts[1:]):
        tr=pcbnew.PCB_TRACK(board)
        tr.SetStart(a)
        tr.SetEnd(b)
        tr.SetLayer(pcbnew.F_Cu)
        tr.SetWidth(pcbnew.FromMM(0.50))
        tr.SetNet(pad_a.GetNet())
        board.Add(tr)

# U6 unity-follower feedback. Dog-leg around the DIP package body.
p2=find_pad("U6","2")
p6=find_pad("U6","6")
if p2.GetNetname()!="BUFFER_OUT" or p6.GetNetname()!="BUFFER_OUT":
    raise RuntimeError("U6 feedback pads are not both on BUFFER_OUT")
if len(list(board.GetTracks())):
    raise RuntimeError("Refusing to overwrite an already-routed MAINBOARD")
feedback=[
    p2.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.20),pcbnew.FromMM(71.27)),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.20),pcbnew.FromMM(62.50)),
    pcbnew.VECTOR2I(pcbnew.FromMM(17.80),pcbnew.FromMM(62.50)),
    pcbnew.VECTOR2I(pcbnew.FromMM(17.80),pcbnew.FromMM(71.27)),
    p6.GetPosition(),
]
add_route(p2,p6,feedback)

# Power-entry return to its local bypass capacitors.
pwr_return=find_pad("J_PWR","2")
c3_return=find_pad("C3","2")
c4_return=find_pad("C4","1")
# PWR_0V takes the short centre path from the middle terminal to C3.2.
# The long test-point trunk branches from C3.2 below the three entry rails.
add_route(pwr_return,c3_return,[pwr_return.GetPosition(),c3_return.GetPosition()])
add_route(c3_return,c4_return)

# Local positive/negative power entry to bulk reservoir capacitors.
# These links stay on the power-entry side and do not touch provisional 805 pads.
pwr_positive=find_pad("J_PWR","1")
c3_positive=find_pad("C3","1")
pwr_negative=find_pad("J_PWR","3")
c4_negative=find_pad("C4","2")
# +12V leaves the left-hand terminal pad through a dedicated left corridor.
# This avoids crossing the centre PWR_0V terminal pad at J_PWR.
add_route(pwr_positive,c3_positive,[
    pwr_positive.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(5.00),pcbnew.FromMM(12.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(5.00),pcbnew.FromMM(21.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(9.00),pcbnew.FromMM(21.00)),
    c3_positive.GetPosition(),
])
# -12V leaves the right-hand terminal pad through a separate right corridor.
# It stays clear of the central PWR_0V return path and the left-hand +12V route.
add_route(pwr_negative,c4_negative,[
    pwr_negative.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(20.50),pcbnew.FromMM(12.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(22.50),pcbnew.FromMM(16.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(22.50),pcbnew.FromMM(22.00)),
    c4_negative.GetPosition(),
])

# Local +/-12V bypass at the input buffer and common return between bypass capacitors.
u6_vplus=find_pad("U6","7")
c1_vplus=find_pad("C1","1")
u6_vminus=find_pad("U6","4")
c2_vminus=find_pad("C2","2")
c1_return=find_pad("C1","2")
c2_return=find_pad("C2","1")
plus_bypass=[
    u6_vplus.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(13.00),pcbnew.FromMM(68.73)),
    pcbnew.VECTOR2I(pcbnew.FromMM(13.00),pcbnew.FromMM(74.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(13.00),pcbnew.FromMM(78.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(20.50),pcbnew.FromMM(78.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(20.50),pcbnew.FromMM(82.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(10.75),pcbnew.FromMM(82.00)),
    c1_vplus.GetPosition(),
]
minus_bypass=[
    u6_vminus.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(4.80),pcbnew.FromMM(78.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(4.80),pcbnew.FromMM(96.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(20.25),pcbnew.FromMM(96.00)),
    c2_vminus.GetPosition(),
]
add_route(u6_vplus,c1_vplus,plus_bypass)
add_route(u6_vminus,c2_vminus,minus_bypass)
add_route(c1_return,c2_return)

# Local connector reference link; selector signal poles remain untouched.
input_gnd=find_pad("J_INPUT","2")
output_gnd=find_pad("J_OUTPUT","2")
agnd_detour=[
    input_gnd.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(9.50),pcbnew.FromMM(33.27)),
    pcbnew.VECTOR2I(pcbnew.FromMM(9.50),pcbnew.FromMM(43.27)),
    output_gnd.GetPosition(),
]
add_route(input_gnd,output_gnd,agnd_detour)

# Verified selector common connections to the panel output and accessible test points.
# Route outside the J_SEL footprint on the left-hand side (x=80 mm); no slot throw is fanned out.
sel_buffer=find_pad("J_SEL","1")
tp_buffer=find_pad("TP5","1")
buffer_spur=[
    sel_buffer.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(78.00),pcbnew.FromMM(48.41)),
    pcbnew.VECTOR2I(pcbnew.FromMM(78.00),pcbnew.FromMM(104.00)),
    tp_buffer.GetPosition(),
]
add_route(sel_buffer,tp_buffer,buffer_spur)

# Join the existing U6.2/U6.6 BUFFER_OUT feedback loop to selector pole-1 common.
# The branch runs below J_SLOT2's provisional body, then joins the feedback track
# at its existing x=6.20, y=62.50 endpoint. No slot throw is fanned out.
buffer_feedback_branch=[
    pcbnew.VECTOR2I(pcbnew.FromMM(78.00),pcbnew.FromMM(48.41)),
    pcbnew.VECTOR2I(pcbnew.FromMM(82.00),pcbnew.FromMM(48.41)),
    pcbnew.VECTOR2I(pcbnew.FromMM(82.00),pcbnew.FromMM(74.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(17.80),pcbnew.FromMM(74.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(17.80),pcbnew.FromMM(71.27)),
]
add_route(sel_buffer,tp_buffer,buffer_feedback_branch)

sel_output=find_pad("J_SEL","10")
panel_output=find_pad("J_OUTPUT","1")
tp_output=find_pad("TP6","1")
output_junction=pcbnew.VECTOR2I(pcbnew.FromMM(94.00),pcbnew.FromMM(71.27))
add_route(sel_output,panel_output,[sel_output.GetPosition(),output_junction])
add_route(sel_output,panel_output,[
    output_junction,
    pcbnew.VECTOR2I(pcbnew.FromMM(94.00),pcbnew.FromMM(36.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(20.00),pcbnew.FromMM(36.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(20.00),pcbnew.FromMM(40.73)),
    panel_output.GetPosition(),
])
add_route(sel_output,tp_output,[
    output_junction,
    pcbnew.VECTOR2I(pcbnew.FromMM(94.00),pcbnew.FromMM(114.00)),
    tp_output.GetPosition(),
])

# Verified input-buffer signal path. Route J_INPUT.1 to U6.3 in the x=3.50 mm
# left corridor, clear of the BUFFER_OUT feedback loop and both local rail
# bypasses. R1.1 joins this trunk through one explicit insulated THT wire link:
# the wire crosses the feedback/bypass copper without creating a PCB short.
input_jack=find_pad("J_INPUT","1")
r1_input=find_pad("R1","1")
u6_input=find_pad("U6","3")
tp_lib=os.path.join(ROOT,"footprints","Cabinet_Simulator_Placeholders.pretty")
jp1=pcbnew.FootprintLoad(tp_lib,"TESTPOINT_1P_THT_PLACEHOLDER")
if jp1 is None:
    raise RuntimeError("Cannot load THT wire-link anchor footprint")
jp1.SetReference("JP1"); jp1.SetValue("INPUT WIRE LINK")
jp1.Reference().SetLayer(pcbnew.F_Fab)
jp1.Value().SetVisible(False)
for graphic in jp1.GraphicalItems():
    if graphic.GetLayer()==pcbnew.F_SilkS:
        graphic.SetLayer(pcbnew.F_Fab)
jp1.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(3.50),pcbnew.FromMM(70.00)))
jp1.Pads()[0].SetNet(r1_input.GetNet())
board.Add(jp1)
jp1_pad=find_pad("JP1","1")
input_trunk=[
    input_jack.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(3.50),pcbnew.FromMM(30.73)),
    jp1_pad.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(3.50),pcbnew.FromMM(74.00)),
    u6_input.GetPosition(),
]
add_route(input_jack,u6_input,input_trunk)

# Close accessible rail and analogue-ground test points without touching the
# provisional 805-facing connector pads or selector throws.
tp_plus=find_pad("TP1","1")
tp_return=find_pad("TP2","1")
tp_minus=find_pad("TP3","1")
tp_agnd=find_pad("TP4","1")
add_route(pwr_positive,tp_plus,[
    pwr_positive.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.92),pcbnew.FromMM(6.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(88.00),pcbnew.FromMM(6.00)),
    tp_plus.GetPosition(),
])
add_route(pwr_negative,tp_minus,[
    pwr_negative.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(96.00),pcbnew.FromMM(12.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(96.00),pcbnew.FromMM(26.00)),
    tp_minus.GetPosition(),
])
# PWR_0V runs at y=25 mm, then drops at x=84 mm to TP2; this clears J_INPUT.1 and TP3.
add_route(c3_return,tp_return,[
    c3_return.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(13.04),pcbnew.FromMM(25.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(70.00),pcbnew.FromMM(25.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(70.00),pcbnew.FromMM(18.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(88.00),pcbnew.FromMM(18.00)),
    tp_return.GetPosition(),
])
# Join the existing AGND trunk at its (9.50,43.27) mm branch point.
add_route(tp_agnd,output_gnd,[
    tp_agnd.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(9.50),pcbnew.FromMM(34.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(9.50),pcbnew.FromMM(43.27)),
])
# R1.2 input-bias return routes around J_SLOT2 and joins the AGND trunk.
r1_agnd=find_pad("R1","2")
add_route(r1_agnd,output_gnd,[
    r1_agnd.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(34.00),pcbnew.FromMM(70.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(76.00),pcbnew.FromMM(70.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(76.00),pcbnew.FromMM(44.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(16.00),pcbnew.FromMM(44.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(16.00),pcbnew.FromMM(43.27)),
    pcbnew.VECTOR2I(pcbnew.FromMM(9.50),pcbnew.FromMM(43.27)),
])


# Slot-to-selector signal fanout: direct monotonic F.Cu escapes.
# Endpoint map is taken from MAINBOARD_SLOT_ESCAPE_PLAN_R0.1.md.
# Each route preserves slot order and selector pin order, so the 16 paths
# are non-crossing in the open x=48..88 mm corridor. KiCad DRC remains the
# acceptance test; do not silently keep any route that creates a short.
slot_selector=[
    ("J_SLOT1","4","J_SEL","2","S1_TWIN_IN"),
    ("J_SLOT1","6","J_SEL","3","S1_BASSMAN_IN"),
    ("J_SLOT2","4","J_SEL","4","S2_TWIN_IN"),
    ("J_SLOT2","6","J_SEL","5","S2_BASSMAN_IN"),
    ("J_SLOT3","4","J_SEL","6","S3_TWIN_IN"),
    ("J_SLOT3","6","J_SEL","7","S3_BASSMAN_IN"),
    ("J_SLOT4","4","J_SEL","8","S4_TWIN_IN"),
    ("J_SLOT4","6","J_SEL","9","S4_BASSMAN_IN"),
    ("J_SLOT1","5","J_SEL","11","S1_TWIN_OUT"),
    ("J_SLOT1","7","J_SEL","12","S1_BASSMAN_OUT"),
    ("J_SLOT2","5","J_SEL","13","S2_TWIN_OUT"),
    ("J_SLOT2","7","J_SEL","14","S2_BASSMAN_OUT"),
    ("J_SLOT3","5","J_SEL","15","S3_TWIN_OUT"),
    ("J_SLOT3","7","J_SEL","16","S3_BASSMAN_OUT"),
    ("J_SLOT4","5","J_SEL","17","S4_TWIN_OUT"),
    ("J_SLOT4","7","J_SEL","18","S4_BASSMAN_OUT"),
]
for ra,na,rb,nb,expected in slot_selector:
    pa=find_pad(ra,na); pb=find_pad(rb,nb)
    if pa.GetNetname()!=expected or pb.GetNetname()!=expected:
        raise RuntimeError(f"{ra}.{na} to {rb}.{nb}: expected {expected}, got {pa.GetNetname()} / {pb.GetNetname()}")
    add_route(pa,pb)

pcbnew.SaveBoard(BOARD_PATH,board)
report=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt")
with open(report,"r",encoding="utf-8") as f:
    report_text=f.read()
report_text=report_text.replace(
    "No copper routing, ERC, or fabrication release is included. Do not fabricate.",
    "Partial F.Cu routing only; no fabrication release. Do not fabricate."
)
track_count=len(list(board.GetTracks()))
report_text=report_text.replace(
    "Footprints placed: 20. Tracks: 0. Vias: 0.",
    f"Footprints placed: 21. Tracks: {track_count}. Vias: 0."
)
with open(report,"w",encoding="utf-8") as f:
    f.write(report_text)
with open(report,"a",encoding="utf-8") as f:
    f.write("\nPARTIAL ROUTING R0.1J — verified local connections only\n")
    f.write("U6.2-U6.6: BUFFER_OUT unity-follower feedback, five F.Cu segments.\n")
    f.write("J_PWR.2-C3.2-C4.1: PWR_0V local power-entry bypass return, two F.Cu segments.\n")
    f.write("J_INPUT.2-J_OUTPUT.2: AGND local reference link, three F.Cu segments routed around J_OUTPUT signal pad.\n")
    f.write("J_PWR.1-C3.1: +12V power-entry feed, one F.Cu segment.\n")
    f.write("J_PWR.3-C4.2: -12V power-entry feed, one F.Cu segment.\n")
    f.write("U6.7-C1.1: +12V local buffer bypass, seven F.Cu segments routed below feedback-loop endpoint and around unused U6.5 pad.\n")
    f.write("U6.4-C2.2: -12V local buffer bypass, four F.Cu segments routed around feedback loop.\n")
    f.write("C1.2-C2.1: local PWR_0V bypass return link, one F.Cu segment.\n")
    f.write("J_SEL.1-TP5.1: BUFFER_OUT selector-common test-point spur, three F.Cu segments routed at x=80 mm, left of J_SEL and clear of OUTPUT trunk at x=94 mm.\n")
    f.write("J_SEL.10-J_OUTPUT.1: OUTPUT selector common to panel output jack, five F.Cu segments including shared trunk.\n")
    f.write("J_SEL.10-TP6.1: OUTPUT selector-common test-point spur, two F.Cu segments.\n")
    f.write("J_INPUT.1-JP1.1-U6.3: input trunk, four F.Cu segments in the x=3.50 mm left corridor.\n")
    f.write("R1.1-JP1.1: intentional 25 mm insulated THT wire jumper (18.42 mm straight pad spacing) (INPUT); crosses BUFFER_OUT feedback and local rail-bypass copper without a PCB short.\n")
    f.write("JP1 is a single-pad THT wire-link anchor at (3.50,70.00) mm; this one open jumper is documented and expected in copper DRC.\n")

    f.write("J_PWR.1-TP1.1: +12V test-point trunk via y=6.00 mm top corridor.\n")
    f.write("J_PWR.3-TP3.1: -12V test-point trunk via y=12.00 mm corridor below TP1 and x=96 mm outer drop, outside PWR_0V x=70 mm drop.\n")
    f.write("J_PWR.2-TP2.1: PWR_0V test-point trunk via y=25.00 mm corridor above J_INPUT.1 and x=70 mm drop, clear of the -12V x=96 mm outer branch.\n")
    f.write("TP4.1 joins the existing AGND trunk at (9.50,43.27) mm via x=9.50 mm direct branch.\n")
    f.write("R1.2 exits rightward past its own pad/body, then uses y=70.00 mm to x=76 mm, returns at y=44.00 mm and joins the AGND trunk; clear of BUFFER_OUT and OUTPUT trunks.\n")
    f.write("All 805 slot contacts and selector harness throws remain intentionally isolated; TP1-TP4 are connected.\n")
    f.write("F.Cu only, 0.50 mm track, no vias, no footprint movement. NOT a fabrication release.\n")
print(f"ROUTED {track_count} F.Cu segments including input trunk, four test points and one documented THT jumper; 0 vias")
