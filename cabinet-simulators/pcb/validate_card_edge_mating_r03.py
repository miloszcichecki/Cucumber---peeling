#!/usr/bin/env python3
"""Verify the one-sided 1x8 card fingers mate to one row of the 2x8 socket."""
import os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
CAB=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
MAIN=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb")
TOL=0.03

def near(a,b,label):
    if abs(a-b)>TOL:
        raise RuntimeError("%s: %.3f != %.3f mm"%(label,a,b))

def get_fp(board,ref):
    hits=[fp for fp in board.GetFootprints() if fp.GetReference()==ref]
    if len(hits)!=1:
        raise RuntimeError("Expected one footprint %s, got %d"%(ref,len(hits)))
    return hits[0]

def get_pads(fp):
    return {p.GetNumber():p for p in fp.Pads()}

cab=pcbnew.LoadBoard(CAB)
main=pcbnew.LoadBoard(MAIN)
if cab is None or main is None:
    raise RuntimeError("Missing generated CAB-FENDER or MAINBOARD PCB")
j1=get_pads(get_fp(cab,"J1"))
if set(j1)!={str(i) for i in range(1,9)}:
    raise RuntimeError("J1 must contain exactly eight physical edge fingers")

if j1["4"].GetNetname()==j1["6"].GetNetname():
    raise RuntimeError("Twin and Bassman input nets must remain separate on the cabinet card")
if j1["5"].GetNetname()==j1["7"].GetNetname():
    raise RuntimeError("Twin and Bassman output nets must remain separate on the cabinet card")

for i in range(1,9):
    p=j1[str(i)]
    if not p.IsOnLayer(pcbnew.F_Cu):
        raise RuntimeError("J1.%d is not an F.Cu edge finger"%i)
    if p.GetNetname()=="":
        raise RuntimeError("J1.%d has no assigned net"%i)
    if p.GetSize().x < pcbnew.FromMM(2.79) or p.GetSize().y < pcbnew.FromMM(5.49):
        raise RuntimeError("J1.%d finger geometry unexpectedly changed"%i)
    near(pcbnew.ToMM(p.GetPosition().y)+2.75,175.0,"J1.%d reaches board edge"%i)
for i in range(1,8):
    a=pcbnew.ToMM(j1[str(i)].GetPosition().x)
    b=pcbnew.ToMM(j1[str(i+1)].GetPosition().x)
    near(b-a,3.96,"J1 pitch %d-%d"%(i,i+1))

# Daughtercard input nets remain distinct. The MAINBOARD intentionally joins
# both card input contacts to the shared U7 channel-B CAB_INPUT fanout bus.
def expected_slot_net(slot,pin):
    fixed={1:"+12V",2:"-12V",3:"PWR_0V",8:"AGND"}
    if pin in fixed:
        return fixed[pin]
    names={
        4:"CAB_INPUT",
        5:"SLOT%d_SIM_A_OUT"%slot,
        6:"CAB_INPUT",
        7:"SLOT%d_SIM_B_OUT"%slot,
    }
    return names[pin]

for slot in range(1,5):
    fp=get_fp(main,"J_SLOT%d"%slot)
    pads=get_pads(fp)
    if set(pads)!={str(i) for i in range(1,17)}:
        raise RuntimeError("J_SLOT%d must retain 16 socket pins"%slot)
    active=[pads[str(i)] for i in range(1,9)]
    unused=[pads[str(i)] for i in range(9,17)]
    xs1=[pcbnew.ToMM(p.GetPosition().x) for p in active]
    xs2=[pcbnew.ToMM(p.GetPosition().x) for p in unused]
    y1=sorted(pcbnew.ToMM(p.GetPosition().y) for p in active)
    y2=sorted(pcbnew.ToMM(p.GetPosition().y) for p in unused)
    x1=sum(xs1)/8; x2=sum(xs2)/8
    near(abs(x1-x2),5.04,"J_SLOT%d row spacing"%slot)
    near(max(xs1)-min(xs1),0.0,"J_SLOT%d active row straightness"%slot)
    near(max(xs2)-min(xs2),0.0,"J_SLOT%d unused row straightness"%slot)
    for i in range(7):
        near(y1[i+1]-y1[i],3.96,"J_SLOT%d active row pitch"%slot)
        near(y2[i+1]-y2[i],3.96,"J_SLOT%d unused row pitch"%slot)
    for pin in range(1,9):
        card_net=j1[str(pin)].GetNetname()
        slot_net=active[pin-1].GetNetname()
        wanted=expected_slot_net(slot,pin)
        if slot_net != wanted:
            raise RuntimeError("J_SLOT%d.%d expected backplane net %s, got %s"%(slot,pin,wanted,slot_net))
        if not card_net:
            raise RuntimeError("CAB J1.%d has no card-side net"%pin)
    if any(p.GetNetname() not in ("", "unconnected-(J_SLOT%d-Pad%d)"%(slot,int(p.GetNumber()))) for p in unused):
        raise RuntimeError("J_SLOT%d opposite spring row must remain electrically unused"%slot)
    print("J_SLOT%d: eight active positions match the shared-input/output-only selector map; opposite row NC"%slot)

print("PASS: card-side Twin/Bassman inputs and outputs remain independent.")
print("PASS: both input contacts on every MAINBOARD slot share CAB_INPUT; outputs remain slot-specific.")
print("PASS: one F.Cu row of eight CAB fingers mates to one row of eight 805 springs; opposite spring row unused.")
