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
add_route(pwr_return,c3_return)
add_route(c3_return,c4_return)

# Local positive/negative power entry to bulk reservoir capacitors.
# These links stay on the power-entry side and do not touch provisional 805 pads.
pwr_positive=find_pad("J_PWR","1")
c3_positive=find_pad("C3","1")
pwr_negative=find_pad("J_PWR","3")
c4_negative=find_pad("C4","2")
add_route(pwr_positive,c3_positive)
add_route(pwr_negative,c4_negative)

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
    pcbnew.VECTOR2I(pcbnew.FromMM(80.00),pcbnew.FromMM(48.41)),
    pcbnew.VECTOR2I(pcbnew.FromMM(80.00),pcbnew.FromMM(104.00)),
    tp_buffer.GetPosition(),
]
add_route(sel_buffer,tp_buffer,buffer_spur)

# Join the existing U6.2/U6.6 BUFFER_OUT feedback loop to selector pole-1 common.
# The branch runs below J_SLOT2's provisional body, then joins the feedback track
# at its existing x=6.20, y=62.50 endpoint. No slot throw is fanned out.
buffer_feedback_branch=[
    pcbnew.VECTOR2I(pcbnew.FromMM(80.00),pcbnew.FromMM(48.41)),
    pcbnew.VECTOR2I(pcbnew.FromMM(80.00),pcbnew.FromMM(58.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.20),pcbnew.FromMM(58.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.20),pcbnew.FromMM(62.50)),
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

# Verified input-buffer signal path. Pad coordinates are from the current
# generated MAINBOARD KiCad DRC report, not estimated from nominal body centres.
# Route on the far-left corridor (x=5.50 mm), clear of the AGND jack-sleeve
# link at x=9.50 mm and outside the provisional 805 connector fields.
input_jack=find_pad("J_INPUT","1")
r1_input=find_pad("R1","1")
u6_input=find_pad("U6","3")
input_trunk=[
    input_jack.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(5.50),pcbnew.FromMM(30.73)),
    pcbnew.VECTOR2I(pcbnew.FromMM(5.50),pcbnew.FromMM(63.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(5.50),pcbnew.FromMM(71.27)),
    u6_input.GetPosition(),
]
add_route(input_jack,u6_input,input_trunk)
# R1.1 branches into the same trunk at (5.50,63.00); only the two branch
# segments are added here, avoiding duplicate copper on the shared trunk.
branch_points=[
    r1_input.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(21.92),pcbnew.FromMM(63.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(5.50),pcbnew.FromMM(63.00)),
]
for a,b in zip(branch_points,branch_points[1:]):
    tr=pcbnew.PCB_TRACK(board)
    tr.SetStart(a); tr.SetEnd(b); tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50)); tr.SetNet(r1_input.GetNet())
    board.Add(tr)

# Power-entry rails to their accessible THT service test points. These links
# stay above the first slot connector field and to the right of the power jack;
# no provisional 805 contact is used as a routing anchor.
tp_plus=find_pad("TP1","1")
tp_return=find_pad("TP2","1")
tp_minus=find_pad("TP3","1")
add_route(pwr_positive,tp_plus,[
    pwr_positive.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.92),pcbnew.FromMM(8.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(88.00),pcbnew.FromMM(8.00)),
    tp_plus.GetPosition(),
])
add_route(pwr_return,tp_return,[
    pwr_return.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(12.00),pcbnew.FromMM(3.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(84.00),pcbnew.FromMM(3.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(84.00),pcbnew.FromMM(18.00)),
    tp_return.GetPosition(),
])
add_route(pwr_negative,tp_minus,[
    pwr_negative.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(17.08),pcbnew.FromMM(5.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(96.00),pcbnew.FromMM(5.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(96.00),pcbnew.FromMM(26.00)),
    tp_minus.GetPosition(),
])

pcbnew.SaveBoard(BOARD_PATH,board)
report=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt")
with open(report,"r",encoding="utf-8") as f:
    report_text=f.read()
report_text=report_text.replace(
    "No copper routing, ERC, or fabrication release is included. Do not fabricate.",
    "Partial F.Cu routing only; no fabrication release. Do not fabricate."
)
report_text=report_text.replace(
    "Footprints placed: 20. Tracks: 0. Vias: 0.",
    "Footprints placed: 20. Tracks: 54. Vias: 0."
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
    f.write("J_INPUT.1-R1.1-U6.3: input signal path, six F.Cu segments using the left-side x=5.50 mm corridor.\n")
    f.write("J_PWR.1/2/3 to TP1/TP2/TP3: +12V, PWR_0V and -12V service links, eleven F.Cu segments.\n")
    f.write("All 805 slot contacts, selector harness throws, slot rail distribution and external I/O remain unrouted.\n")
    f.write("F.Cu only, 0.50 mm track, no vias, no footprint movement. NOT a fabrication release.\n")
print("ROUTED 54 F.Cu segments including input path and power-entry service test points; 0 vias")
