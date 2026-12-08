#!/usr/bin/env python3
"""Build a DRC-derived wire-link schedule; track endpoints map to nearest same-net THT pads."""
import csv,math,os,re,pcbnew
R=os.path.dirname(os.path.abspath(__file__))
BOARD=os.path.join(R,"MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb")
DRC=os.path.join(R,"MAINBOARD_4SLOT_PLACEMENT_DRC_R0.2.txt")
CSV=os.path.join(R,"MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.2.csv")
REPORT=os.path.join(R,"MAINBOARD_WIRE_JUMPER_SCHEDULE_REPORT_R0.2.txt")
HEADER=["Designator","Net","From_Ref","From_Pad","From_X_mm","From_Y_mm","To_Ref","To_Pad","To_X_mm","To_Y_mm","Straight_Length_mm","Cut_Length_mm","From_Source","To_Source","Wire_Color","Wire_Spec","Installation"]
COLORS=["Green","Blue","Yellow","Orange","Violet","White","Red","Black"]
WIRE="30AWG PTFE insulated wire"
INSTALL="Proposed only; direct solder to existing THT pads; insulated above F.Cu; keep clear of card insertion areas; continuity-test after installation"
PTH=re.compile(r"@\(([-+]?\d+(?:\.\d+)?) mm,\s*([-+]?\d+(?:\.\d+)?) mm\):\s*PTH pad\s+(\d+)\s+\[([^\]]+)\]\s+of\s+([A-Za-z0-9_]+)")
TRACK=re.compile(r"@\(([-+]?\d+(?:\.\d+)?) mm,\s*([-+]?\d+(?:\.\d+)?) mm\):\s*Track\s+\[([^\]]+)\]\s+on F\.Cu,\s*length\s+([-+]?\d+(?:\.\d+)?) mm")
BLOCK=re.compile(r"\[unconnected_items\]: Missing connection between items\s*\n(.*?)(?=\n\[|\n\*\* Found|\n\*\* End|\Z)",re.S)
MAX_MM=25.0
def pads_for(b):
 out=[]
 for f in b.GetFootprints():
  for p in f.Pads():
   n=p.GetNetname()
   if not n or n in ("NC","<no net>"):continue
   q=p.GetPosition();out.append({"ref":f.GetReference(),"pad":p.GetNumber(),"x":pcbnew.ToMM(q.x),"y":pcbnew.ToMM(q.y),"net":n})
 return out
def item(line,pads):
 m=PTH.search(line)
 if m:
  x,y,num,net,ref=m.groups();x=float(x);y=float(y)
  a=[p for p in pads if p["ref"]==ref and p["pad"]==num]
  if len(a)!=1:raise RuntimeError("PTH pad missing/ambiguous %s.%s"%(ref,num))
  p=a[0]
  if abs(p["x"]-x)>.02 or abs(p["y"]-y)>.02 or p["net"]!=net:raise RuntimeError("PTH/DRC mismatch %s.%s"%(ref,num))
  return dict(p,source="PTH")
 m=TRACK.search(line)
 if m:
  x,y,net,_=m.groups();x=float(x);y=float(y)
  a=[p for p in pads if p["net"]==net]
  if not a:raise RuntimeError("No THT pad on track net "+net)
  a.sort(key=lambda p:math.hypot(p["x"]-x,p["y"]-y));p=a[0];d=math.hypot(p["x"]-x,p["y"]-y)
  if d>MAX_MM:raise RuntimeError("Nearest same-net THT pad %.1fmm from track (%s)"%(d,net))
  return dict(p,source="TRACK->%s.%s %.1fmm"%(p["ref"],p["pad"],d))
 raise RuntimeError("Unsupported DRC item: "+line.strip())
def main():
 for p in (BOARD,DRC):
  if not os.path.isfile(p):raise RuntimeError("Missing same-run file "+p)
 b=pcbnew.LoadBoard(BOARD)
 if b is None:raise RuntimeError("Could not load MAINBOARD R0.2")
 pads=pads_for(b);drc=open(DRC,encoding="utf-8",errors="replace").read();blocks=list(BLOCK.finditer(drc))
 rows=[];bad=[]
 for i,m in enumerate(blocks,1):
  lines=[x.strip() for x in m.group(1).splitlines() if x.strip() and "@(" in x]
  if len(lines)!=2:bad.append("Pair %d does not contain two items"%i);continue
  try:a=item(lines[0],pads);z=item(lines[1],pads)
  except Exception as e:bad.append("Pair %d: %s"%(i,e));continue
  if a["net"]!=z["net"]:bad.append("Pair %d net mismatch"%i);continue
  if a["ref"]==z["ref"] and a["pad"]==z["pad"]:
   bad.append("Pair %d track components both map to %s.%s"%(i,a["ref"],a["pad"]));continue
  dist=math.hypot(z["x"]-a["x"],z["y"]-a["y"])
  rows.append({"Designator":"WJ%d"%(len(rows)+1),"Net":a["net"],"From_Ref":a["ref"],"From_Pad":a["pad"],
   "From_X_mm":"%.3f"%a["x"],"From_Y_mm":"%.3f"%a["y"],"To_Ref":z["ref"],"To_Pad":z["pad"],
   "To_X_mm":"%.3f"%z["x"],"To_Y_mm":"%.3f"%z["y"],"Straight_Length_mm":"%.1f"%dist,
   "Cut_Length_mm":str(int(math.ceil(dist+12))),"From_Source":a["source"],"To_Source":z["source"],
   "Wire_Color":COLORS[len(rows)%len(COLORS)],"Wire_Spec":WIRE,"Installation":INSTALL})
 with open(CSV,"w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=HEADER);w.writeheader();w.writerows(rows)
 with open(REPORT,"w",encoding="utf-8") as f:
  f.write("MAINBOARD R0.2 DRC-DERIVED INSULATED JUMPER SCHEDULE\n")
  f.write("Generated direct THT-to-THT proposals: %d\nParsed DRC open pairs: %d\nUnresolved pairs: %d\n\n"%(len(rows),len(blocks),len(bad)))
  for r in rows:f.write("%s %s: %s.%s [%s] -> %s.%s [%s], %.1fmm straight, %smm cut\n"%
   (r["Designator"],r["Net"],r["From_Ref"],r["From_Pad"],r["From_Source"],r["To_Ref"],r["To_Pad"],r["To_Source"],float(r["Straight_Length_mm"]),r["Cut_Length_mm"]))
  if bad:
   f.write("\nUNRESOLVED — NOT REPRESENTED AS JUMPERS\n")
   for x in bad:f.write("- "+x+"\n")
  f.write("\nAll entries are proposals, not installed copper. Install and continuity-test before sign-off.\n")
 print("MAINBOARD_WJ_SCHEDULE rows=%d drc_pairs=%d unresolved=%d"%(len(rows),len(blocks),len(bad)))
if __name__=="__main__":main()
