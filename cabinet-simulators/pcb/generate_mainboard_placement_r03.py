#!/usr/bin/env python3
"""Generate MAINBOARD dual-input R0.3 KiCad placement. THT only; not a fabrication release."""
import csv, os, pcbnew
ROOT=os.path.dirname(os.path.abspath(__file__))
MANIFEST=os.path.join(ROOT,"MAINBOARD_PAD_NETLIST_R0.3.csv")
OUT=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb")
REPORT=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.3.txt")
def mm(v): return pcbnew.FromMM(float(v))
def v2(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))
with open(MANIFEST,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
padnets={}
for r in rows: padnets.setdefault(r["Ref"],{})[r["Pad"]]=r["Net"]
nets=sorted({n for m in padnets.values() for n in m.values() if n not in ("NC","")})
board=pcbnew.BOARD(); board.SetFileName(OUT)
pts=[(0,0),(140,0),(140,170),(0,170)]
for a,b in zip(pts,pts[1:]+pts[:1]):
    e=pcbnew.PCB_SHAPE(); e.SetShape(pcbnew.SHAPE_T_SEGMENT); e.SetStart(v2(*a)); e.SetEnd(v2(*b)); e.SetLayer(pcbnew.Edge_Cuts); e.SetWidth(mm(0.05)); board.Add(e)
net_objects={}
for name in nets:
    n=pcbnew.NETINFO_ITEM(board,name); board.Add(n); net_objects[name]=n
def load_fp(fp_id):
    lib,name=fp_id.split(":",1)
    if lib=="Cabinet_Simulator_Placeholders": path=os.path.join(ROOT,"footprints","Cabinet_Simulator_Placeholders.pretty")
    else: path=os.path.join("/usr/share/kicad/footprints",lib+".pretty")
    if not os.path.isdir(path): raise RuntimeError("Missing footprint library "+path)
    fp=pcbnew.FootprintLoad(path,name)
    if fp is None: raise RuntimeError("Missing footprint "+fp_id)
    return fp
placed=[]
def add(ref,value,fp_id,x,y,angle=0):
    fp=load_fp(fp_id); fp.SetReference(ref); fp.SetValue(value)
    fp.Reference().SetLayer(pcbnew.F_Fab); fp.Value().SetVisible(False)
    for g in fp.GraphicalItems():
        if g.GetLayer()==pcbnew.F_SilkS: g.SetLayer(pcbnew.F_Fab)
    if angle: fp.SetOrientationDegrees(angle)
    for pad in fp.Pads():
        net=padnets.get(ref,{}).get(pad.GetNumber())
        if net and net not in ("NC","") and net in net_objects: pad.SetNet(net_objects[net])
    bb=fp.GetBoundingBox(False,False)
    px,py=pcbnew.ToMM(bb.GetX()),pcbnew.ToMM(bb.GetY()); w,h=pcbnew.ToMM(bb.GetWidth()),pcbnew.ToMM(bb.GetHeight())
    fp.SetPosition(v2(x-w/2-px,y-h/2-py)); board.Add(fp); placed.append((ref,value,x,y,w,h,angle))
for i,x in enumerate([24.0,50.6,77.2,103.8],1):
    add("J_SLOT%d"%i,"805 16P PLACEHOLDER","Cabinet_Simulator_Placeholders:HONGQIWEI_805_16P_PLACEHOLDER",x,137.0,90)
add("J_PWR","3P 5.08 TERMINAL PLACEHOLDER","Cabinet_Simulator_Placeholders:TB_3P_5.08_PLACEHOLDER",12,12)
add("J_PWR_OUT","MC 1,5 4P PLUG HEADER — CANDIDATE","Cabinet_Simulator_Placeholders:MC_1_5_4P_3.81_THT_CANDIDATE",34,12)
for ref,val,x,y in [
 ("J_INST_IN","INSTRUMENT INPUT HARNESS",12,32),
 ("J_LINE_IN","BALANCED LINE INPUT HARNESS",12,78.5)]:
    add(ref,val,"Cabinet_Simulator_Placeholders:MC_1_5_2P_3.81_THT_CANDIDATE",x,y)
add("J_MODE","MC 1,5 3P PLUG HEADER — CANDIDATE","Cabinet_Simulator_Placeholders:MC_1_5_3P_3.81_THT_CANDIDATE",40,25)
add("J_SEL_A","EXTERNAL 1P8T SELECTOR — THROWS 1–4","Cabinet_Simulator_Placeholders:MC_1_5_4P_3.81_THT_CANDIDATE",120,75,90)
add("J_SEL_B","EXTERNAL 1P8T SELECTOR — THROWS 5–8","Cabinet_Simulator_Placeholders:MC_1_5_4P_3.81_THT_CANDIDATE",120,98,90)
add("JP_PAD","LINE PAD +4dBu / -10dBV","Cabinet_Simulator_Placeholders:HEADER_2X03_2.54_PLACEHOLDER",78,78.5)
add("U6","TLE2071AIP","Package_DIP:DIP-8_W7.62mm",30,38)
add("U7","INA2134PA","Package_DIP:DIP-14_W7.62mm",88,105)
r_fp="Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal"
for ref,val,x,y in [
 ("R1","1M",18,40),("R2","1M",58,106),("R3","1M",58,116),
 ("R4","37.4k 0.1%",52,68),("R5","6.19k 0.1%",52,89),
 ("R6","37.4k 0.1%",65,68),("R7","6.19k 0.1%",65,89),("R8","10k 0.1%",72,96)]:
    add(ref,val,r_fp,x,y)
cap="Cabinet_Simulator_Placeholders:C_MPEM_4U7_100V_P20"
add("C5","MPEM-4U7R20/100 HOT",cap,30,68)
add("C6","MPEM-4U7R20/100 COLD",cap,30,89)
disc="Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm"
for ref,val,x,y in [("C1","100n U6 +12V",40,48),("C2","100n U6 -12V",18,50),
                    ("C7","100n U7 +12V",102,105),("C8","100n U7 -12V",74,105)]:
    add(ref,val,disc,x,y)
rad="Capacitor_THT:CP_Radial_D5.0mm_P2.00mm"
add("C3","10u/25V",rad,12,23); add("C4","10u/25V",rad,20,23)
tp="Cabinet_Simulator_Placeholders:TESTPOINT_1P_THT_PLACEHOLDER"
for ref,val,x,y in [("TP1","+12V",88,10),("TP2","PWR_0V",88,18),("TP3","-12V",88,26),
                    ("TP4","AGND",88,34),("TP5","CAB_INPUT",125,110)]:
    add(ref,val,tp,x,y)
setup=board.GetDesignSettings(); setup.SetCopperLayerCount(2); setup.SetBoardThickness(mm(1.6))
if not pcbnew.SaveBoard(OUT,board): raise RuntimeError("Could not save MAINBOARD R0.3 placement")
with open(REPORT,"w",encoding="utf-8") as f:
    f.write("MAINBOARD dual-input four-slot placement R0.3\nOutline: 140 x 170 mm candidate; chassis holes and final connector order codes open.\n")
    f.write("Manifest rows: %d; placed footprints: %d; initial tracks: 0; vias: 0.\n"%(len(rows),len(placed)))
    f.write("Instrument: J_INST_IN -> 1M load -> U6 TLE2071AIP -> INST_OUT.\n")
    f.write("Line: J_LINE_IN HOT/COLD -> matched 4u7/100V film DC blocks -> symmetric pad -> U7 INA2134PA channel A -> LINE_OUT.\n")
    f.write("JP_PAD: 2x3 THT header; both rows must select the same +4dBu or -10dBV mode.\n")
    f.write("J_MODE selects the conditioned paths; U7 channel B buffers MODE_SELECTED to CAB_INPUT.\n")
    f.write("CAB_INPUT fans to SIM_A and SIM_B inputs on all four cards (eight independent simulations); 1P8T output-only selector common goes directly to MAINBOARD 2.\n")
    f.write("Eight CAB throws leave MAINBOARD 1 on J_SEL_A/J_SEL_B (two 4-position plugs); the external selector common goes directly to MAINBOARD 2. MAINBOARD 1 to 2 carries only +12V, PWR_0V, -12V and AGND on J_PWR_OUT.\\n")
    f.write("THT-only. F.SilkS deliberately blank; assembly identifiers are on F.Fab. F.Cu-only routing intent. Not fabrication release.\n")
    for r in placed: f.write("%s value=%s centre=(%.2f,%.2f) bbox=(%.2f,%.2f) rot=%d\n"%r)
print("WROTE",OUT,"footprints",len(placed),"manifest_rows",len(rows),"nets",len(nets))
