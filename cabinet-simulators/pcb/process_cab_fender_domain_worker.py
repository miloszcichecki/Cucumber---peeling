#!/usr/bin/env python3
# KiCad 9 SES round-trip: footprint signature permits only <=0.02 mm / 0.05 deg serialization drift.
import os,re,sys,json,shutil,subprocess,time,traceback,pcbnew
R=os.path.dirname(os.path.abspath(__file__))
B=os.path.join(R,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
P=os.path.join(R,"CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt")
D=os.path.join(R,"CAB_FENDER_CARD_R07_FREEROUTING_INPUT_R0.1.dsn")
S=os.path.join(R,"CAB_FENDER_FOOTPRINT_SIGNATURE_R0.1.json")
BIN=os.environ.get("FREEROUTING_DIR","/opt/freerouting")
DOM=("SHARED","TWIN","BASSMAN"); SHARED={"+12V","-12V","PWR_0V","AGND"}; LIMIT=900
def sig(b):
 o={}
 for f in b.GetFootprints():
  p=f.GetPosition(); o[f.GetReference()]=(round(pcbnew.ToMM(p.x),4),round(pcbnew.ToMM(p.y),4),round(f.GetOrientationDegrees(),4))
 return o
def signature_differences(expected,actual,tol_mm=0.02,tol_deg=0.05):
 bad=[]; tolerated=[]
 if set(expected)!=set(actual):
  return ["reference set changed: missing=%s extra=%s"%(sorted(set(expected)-set(actual)),sorted(set(actual)-set(expected)))],[]
 for ref in sorted(expected):
  ex=expected[ref]; ac=actual[ref]
  dx=ac[0]-ex[0];dy=ac[1]-ex[1];da=((ac[2]-ex[2]+180.0)%360.0)-180.0
  if abs(dx)>tol_mm or abs(dy)>tol_mm or abs(da)>tol_deg:
   bad.append("%s dx=%.4fmm dy=%.4fmm dAngle=%.3fdeg"%(ref,dx,dy,da))
  elif abs(dx)>0.00005 or abs(dy)>0.00005 or abs(da)>0.001:
   tolerated.append("%s dx=%.4fmm dy=%.4fmm dAngle=%.3fdeg"%(ref,dx,dy,da))
 return bad,tolerated
def router():
 x=os.environ.get("FREEROUTING_BIN")
 if x and os.path.isfile(x): return x
 a=[]
 for root,_,files in os.walk(BIN):
  for n in files:
   q=os.path.join(root,n)
   if n in ("freerouting-cli","freerouting") and os.access(q,os.X_OK): a.append(q)
 if len(a)!=1: raise RuntimeError("Expected one Freerouting CLI, found %r"%a)
 return a[0]
def end(s,i):
 d=0; q=False; esc=False
 for k in range(i,len(s)):
  c=s[k]
  if q:
   if esc: esc=False
   elif c=="\\": esc=True
   elif c=='"': q=False
  elif c=='"': q=True
  elif c=="(": d+=1
  elif c==")":
   d-=1
   if d==0:return k+1
 raise RuntimeError("Unbalanced DSN")
def front(p):
 s=open(p,encoding="utf-8").read(); i=s.find("(layer B.Cu")
 if i<0: raise RuntimeError("No B.Cu block in DSN")
 s=s[:i]+s[end(s,i):]
 s="\n".join(x for x in s.splitlines() if not x.strip().startswith("(via "))+"\n"
 if "(layer B.Cu" in s or "(via " in s or "(layer F.Cu" not in s: raise RuntimeError("F.Cu DSN filter failed")
 open(p,"w",encoding="utf-8").write(s)
def cls(n):
 if n in SHARED:return "SHARED"
 if n in ("IN_TWIN","TW_JACK") or n.startswith(("T","TW_")):return "TWIN"
 if n in ("IN_BASS","BASS_JACK") or n.startswith(("B","BASS_")):return "BASSMAN"
 raise RuntimeError("Unclassified net "+n)
def domain_dsn(p,d):
 s=open(p,encoding="utf-8").read(); i=s.find("(network")
 if i<0: raise RuntimeError("No network section")
 j=end(s,i); n=s[i:j]; c=n.find("(class ")
 if c<0: raise RuntimeError("No net class")
 ms=list(re.finditer(r"\(net\s+([^\s()]+)",n[:c]))
 if not ms: raise RuntimeError("No nets")
 spans=[]; selected=[]
 for m in ms:
  name=m.group(1); a=m.start(); z=end(n,a)
  if cls(name)==d:selected.append(name)
  else:
   block=n[a:z]; pm=re.search(r"\(pins\b",block)
   if pm:
    x=pm.start(); y=end(block,x); spans.append((a,z,block[:x]+"(pins)"+block[y:]))
 if not selected:raise RuntimeError("No nets selected for "+d)
 for a,z,v in reversed(spans):n=n[:a]+v+n[z:]
 open(p,"w",encoding="utf-8").write(s[:i]+n+s[j:])
 return len(selected),len(ms)
def single(b):
 v=[t for t in b.GetTracks() if t.GetClass()=="PCB_VIA"]
 x=[t for t in b.GetTracks() if t.GetClass()!="PCB_VIA" and t.GetLayer()!=pcbnew.F_Cu]
 if v or x:raise RuntimeError("Not single-sided: vias=%d other_tracks=%d"%(len(v),len(x)))
def zero(b):
 # Snapshot the SWIG collection once; do not query GetTracks after removals.
 tracks=list(b.GetTracks())
 vias=[t for t in tracks if t.GetClass()=="PCB_VIA"]
 copper=[t for t in tracks if t.GetClass()!="PCB_VIA"]
 lim=pcbnew.FromMM(.01); degenerate=[]
 for t in copper:
  dx=t.GetEnd().x-t.GetStart().x;dy=t.GetEnd().y-t.GetStart().y
  if dx*dx+dy*dy<=lim*lim:degenerate.append(t)
 for t in degenerate:b.Remove(t)
 return len(degenerate),len(copper)-len(degenerate)
def verify():
 b=pcbnew.LoadBoard(B)
 if b is None:raise RuntimeError("Cannot load final board")
 expected=json.load(open(S,encoding="utf-8"))
 actual=sig(b)
 bad,tolerated=signature_differences(expected,actual,tol_mm=0.02,tol_deg=0.05)
 if bad:raise RuntimeError("Final footprint signature changed beyond tolerance: "+"; ".join(bad[:30]))
 if tolerated:
  print("VERIFY_NOTE footprint serialization drift within tolerance: %d refs (max 0.02mm / 0.05deg)"%len(tolerated))
 single(b); n=len([t for t in b.GetTracks() if t.GetClass()!="PCB_VIA"])
 print("VERIFY_PASS footprints=%d F.Cu_tracks=%d vias=0"%(len(actual),n))
def run(d):
 if d not in DOM:raise RuntimeError("Unknown domain "+d)
 b=pcbnew.LoadBoard(B)
 if b is None:raise RuntimeError("Cannot load board for "+d)
 now=sig(b)
 if not os.path.isfile(S):
  # The first routed domain is configurable (currently SHARED); capture the
  # placement signature before any SES round-trip, regardless of domain name.
  json.dump(now,open(S,"w",encoding="utf-8"),sort_keys=True,indent=2)
 else:
  expected=json.load(open(S,encoding="utf-8"))
  bad,tolerated=signature_differences(expected,now)
  if bad:raise RuntimeError("Footprint signature mismatch before %s: %s"%(d,"; ".join(bad[:20])))
  if tolerated:print("FOOTPRINT_SIGNATURE_ROUNDTRIP_WITHIN_TOLERANCE count=%d max_allowed=0.02mm/0.05deg"%(len(tolerated)))
 sd=os.path.join(R,"CAB_FENDER_CARD_R07_FREEROUTING_%s_R0.1.dsn"%d)
 se=os.path.join(R,"CAB_FENDER_CARD_R07_FREEROUTING_%s_R0.1.ses"%d)
 sl=os.path.join(R,"CAB_FENDER_CARD_R07_FREEROUTING_%s_R0.1.log"%d)
 if not pcbnew.ExportSpecctraDSN(b,D):raise RuntimeError("DSN export failed "+d)
 shutil.copyfile(D,sd);front(sd);count,total=domain_dsn(sd,d)
 cmd=[router(),"-de",sd,"-do",se,"--gui.enabled=false","--router.allowed_via_types=false",
 "--router.autorouter.max_passes=160","--router.autorouter.stagnation_pass_limit=80",
 "--router.optimizer.enabled=false","--router.copperToEdgeClearanceUm=500",
 "--feature_flags.offline_mode=true","--usage_and_diagnostic_data.basic_telemetry=false"]
 t=time.monotonic()
 with open(sl,"w",encoding="utf-8") as f:
  f.write("DOMAIN=%s SELECTED_NETS=%d TOTAL_NETS=%d\nCOMMAND: %s\n"%(d,count,total," ".join(cmd)));f.flush()
  try:r=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,timeout=LIMIT,check=False)
  except subprocess.TimeoutExpired:raise RuntimeError(d+" Freerouting timeout")
 elapsed=time.monotonic()-t
 if not os.path.isfile(se) or os.path.getsize(se)<100:raise RuntimeError("%s no usable SES (exit %d)"%(d,r.returncode))
 route_log=open(sl,encoding="utf-8",errors="replace").read()
 residual=re.findall(r"Auto-routing stage completed:.*?\((\d+) unrouted and (\d+) violations\)",route_log)
 unrouted=int(residual[-1][0]) if residual else -1
 violations=int(residual[-1][1]) if residual else -1
 backup=os.path.join(R,"CAB_FENDER_CARD_R07_PLACEMENT_DOMAIN_PRE_%s.kicad_pcb"%d);shutil.copyfile(B,backup)
 try:
  if not pcbnew.ImportSpecctraSES(b,se):raise RuntimeError("SES import rejected "+d)
  single(b);removed,tracks=zero(b)
  if not pcbnew.SaveBoard(B,b):raise RuntimeError("Save failed "+d)
  os.remove(backup)
 except Exception:
  if os.path.isfile(backup):shutil.copyfile(backup,B);os.remove(backup)
  raise
 line="DOMAIN_PASS domain=%s selected=%d/%d exit=%d elapsed=%.1fs F.Cu_tracks=%d removed_zero=%d vias=0 residual_unrouted=%d router_violations=%d"%(d,count,total,r.returncode,elapsed,tracks,removed,unrouted,violations)
 print(line)
 with open(P,"a",encoding="utf-8") as f:f.write("\n"+line+"\n")
if __name__=="__main__":
 try:
  if len(sys.argv)<2:raise RuntimeError("usage: worker DOMAIN|VERIFY")
  verify() if sys.argv[1]=="VERIFY" else run(sys.argv[1])
 except Exception as e:
  print("DOMAIN_WORKER_FAIL: %s"%e,file=sys.stderr);traceback.print_exc();sys.exit(1)
