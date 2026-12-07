#!/usr/bin/env python3
"""Route short verified adjacent same-net pad pairs on F.Cu only."""
import os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD_PATH=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
board=pcbnew.LoadBoard(BOARD_PATH)

if len(list(board.GetTracks())):
    raise RuntimeError("Refusing to overwrite an already-routed CAB-FENDER card")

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

def add_route(pad_a, pad_b):
    """Add a straight F.Cu link between two verified same-net THT pads."""
    net_a=pad_a.GetNetname()
    net_b=pad_b.GetNetname()
    if not net_a or net_a != net_b:
        raise RuntimeError(f"Refusing route with net mismatch: {net_a} vs {net_b}")
    tr=pcbnew.PCB_TRACK(board)
    tr.SetStart(pad_a.GetPosition())
    tr.SetEnd(pad_b.GetPosition())
    tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50))
    tr.SetNet(pad_a.GetNet())
    board.Add(tr)

pairs=[
    # Existing verified local DIP14 links.
    ("U1","1","U1","2","TW_BUF"),
    ("U3","8","U3","9","BASS_LF_BUF"),
    ("U4","1","U4","2","BASS_OUT"),
    # Short local links in the Twin column.
    ("R28","1","R29","1","TW_SUM_OUT"),
    ("R28","2","R25","2","TW_SUM_N"),
    ("R33","1","R32","1","TW_FINAL"),
    ("R7","1","R8","1","TW_OUT"),
    ("R7","2","R8","2","AGND"),
    ("C8","1","C9","1","T3_X"),
    ("R25","2","R24","2","TW_SUM_N"),
    ("R23","2","R24","2","TW_SUM_N"),
    ("R28","2","R26","2","TW_SUM_N"),
    ("U2","3","R3","2","AGND"),
    # Short local links in the Bassman column.
    ("R43","1","R42","1","BASS_OUT"),
    ("R59","2","R58","2","B_SUM_N"),
    ("R40","1","R41","1","BASS_LF_OUT"),
    ("R40","2","R41","2","AGND"),
    ("R61","2","R60","2","B_SUM_N"),
    ("R58","2","R57","2","B_SUM_N"),
    ("R49","1","C19","1","B2_X"),
    ("R62","2","R59","2","B_SUM_N"),
    ("C23","1","R55","1","B4_X"),
    ("R62","1","R63","1","B_SUM_OUT"),
    # Further short pairs identified in the latest unconnected-item report.
    ("U1","8","U1","9","TW_SPLIT"),
    ("C28","1","C29","2","PWR_0V"),
    ("R10","2","R9","2","TW_INV_N"),
    ("R53","1","C21","2","B3_BP_OUT"),
    ("U1","12","R1","2","AGND"),
    ("U4","5","R34","2","AGND"),
    ("R46","1","C18","1","B1_X"),
    ("R52","1","C21","1","B3_X"),
    ("R21","1","C10","1","T4_X"),
    # Shared Bassman decoupling return links.
    ("C34","1","C33","2","PWR_0V"),
    ("C34","1","C35","2","PWR_0V"),
    ("C25","2","R66","1","BASS_FINAL"),
    ("C27","2","C30","1","PWR_0V"),
    ("R56","1","C23","2","B4_BP_OUT"),
    ("C7","2","U2","6","T2_N"),
]

# +12V links C33.1 to C35.1 around the intervening PWR_0V pad C34.1.
# The detour stays left of the three capacitor pad columns.
a=find_pad("C33","1"); b=find_pad("C35","1")
if a.GetNetname()!="+12V" or b.GetNetname()!="+12V":
    raise RuntimeError("Bassman decoupling +12V pad map changed")
pts=[a.GetPosition(),
     pcbnew.VECTOR2I(pcbnew.FromMM(36.80),pcbnew.FromMM(47.91)),
     pcbnew.VECTOR2I(pcbnew.FromMM(36.80),pcbnew.FromMM(54.91)),
     b.GetPosition()]
for p1,p2 in zip(pts,pts[1:]):
    tr=pcbnew.PCB_TRACK(board)
    tr.SetStart(p1); tr.SetEnd(p2); tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50)); tr.SetNet(a.GetNet()); board.Add(tr)

# AGND Twin attenuation return: detour around R6.2 (TW_OUT).
a=find_pad("R5","2"); b=find_pad("R7","2")
if a.GetNetname()!="AGND" or b.GetNetname()!="AGND":
    raise RuntimeError("Twin AGND attenuation return mapping changed")
pts=[a.GetPosition(),pcbnew.VECTOR2I(pcbnew.FromMM(12.00),pcbnew.FromMM(87.15)),
     pcbnew.VECTOR2I(pcbnew.FromMM(12.00),pcbnew.FromMM(94.15)),b.GetPosition()]
for p1,p2 in zip(pts,pts[1:]):
    tr=pcbnew.PCB_TRACK(board); tr.SetStart(p1); tr.SetEnd(p2); tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50)); tr.SetNet(a.GetNet()); board.Add(tr)
# AGND Bassman attenuation return: detour around R39.2 (BASS_LF_OUT).
a=find_pad("R38","2"); b=find_pad("R40","2")
if a.GetNetname()!="AGND" or b.GetNetname()!="AGND":
    raise RuntimeError("Bassman AGND attenuation return mapping changed")
pts=[a.GetPosition(),pcbnew.VECTOR2I(pcbnew.FromMM(55.20),pcbnew.FromMM(87.15)),
     pcbnew.VECTOR2I(pcbnew.FromMM(55.20),pcbnew.FromMM(94.15)),b.GetPosition()]
for p1,p2 in zip(pts,pts[1:]):
    tr=pcbnew.PCB_TRACK(board); tr.SetStart(p1); tr.SetEnd(p2); tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50)); tr.SetNet(a.GetNet()); board.Add(tr)

# Three AGND DIP14 pin escapes route around the intervening -12V pins.
def add_detour(ref_a,num_a,ref_b,num_b,net_name,x_lane,y_a,y_b):
    a=find_pad(ref_a,num_a); b=find_pad(ref_b,num_b)
    if a.GetNetname()!=net_name or b.GetNetname()!=net_name:
        raise RuntimeError(f"{ref_a}.{num_a}-{ref_b}.{num_b}: expected {net_name}")
    pts=[a.GetPosition(),
         pcbnew.VECTOR2I(pcbnew.FromMM(x_lane),pcbnew.FromMM(y_a)),
         pcbnew.VECTOR2I(pcbnew.FromMM(x_lane),pcbnew.FromMM(y_b)),
         b.GetPosition()]
    for p1,p2 in zip(pts,pts[1:]):
        tr=pcbnew.PCB_TRACK(board); tr.SetStart(p1); tr.SetEnd(p2); tr.SetLayer(pcbnew.F_Cu)
        tr.SetWidth(pcbnew.FromMM(0.50)); tr.SetNet(a.GetNet()); board.Add(tr)

add_detour("U2","12","U2","10","AGND",20.80,73.46,78.54)
# U2 AGND pins 3 and 5 are separated by pin 4 (+12V); x=9.50 mm lane clears R20.1 TW_SPLIT by a wider margin than the rejected x=8.50 mm lane.
add_detour("U2","5","U2","3","AGND",9.50,78.54,73.46)
# U2.10 and U2.5 are opposite AGND pins at the same row; join across the DIP body on F.Cu.
add_route(find_pad("U2","10"),find_pad("U2","5"))
add_detour("U5","5","U5","3","AGND",37.20,78.54,73.46)
add_detour("U4","10","U4","12","AGND",44.50,19.54,14.46)
# Bassman B1_BP_N branch detours around C18.1 (B1_X).
add_detour("R47","2","C18","2","B1_BP_N",55.40,42.02,34.12)
add_detour("R37","1","U3","14","BASS_LF_HP2_OUT",33.50,81.34,88.38)
add_detour("R30","1","C12","1","TW_LP_A",2.00,129.15,137.50)
# T1_N feedback branch passes below C5.1 (T1_X) and approaches C5.2 from the lower side.
a=find_pad("R13","2"); b=find_pad("C5","2")
if a.GetNetname()!="T1_N" or b.GetNetname()!="T1_N":
    raise RuntimeError("T1_N feedback path map changed")
pts=[a.GetPosition(),pcbnew.VECTOR2I(pcbnew.FromMM(21.865),pcbnew.FromMM(101.15)),b.GetPosition()]
for p1,p2 in zip(pts,pts[1:]):
    tr=pcbnew.PCB_TRACK(board); tr.SetStart(p1); tr.SetEnd(p2); tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50)); tr.SetNet(a.GetNet()); board.Add(tr)
# T3_N route avoids C9.1 (T3_X) and R20.2 (T4_X) with a lower dog-leg.
a=find_pad("C9","2"); b=find_pad("R19","2")
if a.GetNetname()!="T3_N" or b.GetNetname()!="T3_N":
    raise RuntimeError("T3_N feedback path map changed")
pts=[a.GetPosition(),
     pcbnew.VECTOR2I(pcbnew.FromMM(9.50),pcbnew.FromMM(59.64)),
     pcbnew.VECTOR2I(pcbnew.FromMM(9.50),pcbnew.FromMM(69.50)),
     pcbnew.VECTOR2I(pcbnew.FromMM(4.25),pcbnew.FromMM(69.50)),
     b.GetPosition()]
for p1,p2 in zip(pts,pts[1:]):
    tr=pcbnew.PCB_TRACK(board); tr.SetStart(p1); tr.SetEnd(p2); tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50)); tr.SetNet(a.GetNet()); board.Add(tr)
for ra,na,rb,nb,label in pairs:
    a=find_pad(ra,na); b=find_pad(rb,nb)
    if a.GetNetname()!=b.GetNetname():
        raise RuntimeError(f"{label}: net mismatch {a.GetNetname()} vs {b.GetNetname()}")
    if a.GetNetname()!=label:
        raise RuntimeError(f"{ra}.{na}-{rb}.{nb}: expected {label}, got {a.GetNetname()}")
    tr=pcbnew.PCB_TRACK(board)
    tr.SetStart(a.GetPosition())
    tr.SetEnd(b.GetPosition())
    tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50))
    tr.SetNet(a.GetNet())
    board.Add(tr)

pcbnew.SaveBoard(BOARD_PATH,board)
report=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt")
with open(report,"r",encoding="utf-8") as f:
    text=f.read()
text=text.replace("F.Cu tracks: 0; vias: 0.", f"F.Cu tracks: {len(list(board.GetTracks()))}; vias: 0.")
text=text.replace("Tracks: 0. This is placement + assigned pad-net data only, not a routed PCB.",
                  f"Tracks: {len(list(board.GetTracks()))}. Verified local same-net links only; all remaining nets stay open.")
with open(report,"w",encoding="utf-8") as f:
    f.write(text)
with open(report,"a",encoding="utf-8") as f:
    f.write("\\nLOCAL ROUTING R0.1O — 38 direct links plus eleven local escapes\\n")
    for ra,na,rb,nb,label in pairs:
        f.write(f"{ra}.{na}-{rb}.{nb} {label}: direct 0.50 mm F.Cu link.\\n")
    f.write("The 38 direct links are local same-net pad connections; eleven detours/escapes route C33.1-C35.1 (+12V) around C34.1; R5.2-R7.2 (AGND) around R6.2; R38.2-R40.2 (AGND) around R39.2; U2.12-U2.10, U5.5-U5.3 and U4.10-U4.12 (AGND) around their intervening -12V pins; R47.2-C18.2 (B1_BP_N) around C18.1. Longer signal runs, power distribution and AGND trunks remain open.\\n")
    f.write("F.Cu only, 0.50 mm width, no vias. Eight J1 edge-finger clearances remain intentional placeholder DRC findings.\\n")
print(f"ROUTED {len(list(board.GetTracks()))} verified local CAB-FENDER F.Cu links; 0 vias")
