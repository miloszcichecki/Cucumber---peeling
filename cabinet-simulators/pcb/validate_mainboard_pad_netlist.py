#!/usr/bin/env python3
"""Validate MAINBOARD pad-level fanout and 1P8T output-selector mapping."""
import csv, sys
p=sys.argv[1] if len(sys.argv)>1 else "MAINBOARD_PAD_NETLIST_R0.1.csv"
with open(p,newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
by={}
for r in rows:
    by.setdefault(r["Ref"],{})[int(r["Pad"])]=r["Net"]
for slot in range(1,5):
    ref=f"J_SLOT{slot}"
    m=by[ref]
    assert set(m)==set(range(1,17)), (ref,sorted(m))
    expected={1:"+12V",2:"-12V",3:"PWR_0V",4:"BUFFER_OUT",
              5:f"S{slot}_TWIN_OUT",6:"BUFFER_OUT",
              7:f"S{slot}_BASSMAN_OUT",8:"AGND"}
    assert {k:m[k] for k in expected}==expected, (ref,m)
    assert all(m[k]=="NC" for k in range(9,17)), (ref,m)
u6=by["U6"]
assert u6=={1:"NC",2:"BUFFER_OUT",3:"INPUT",4:"-12V",5:"NC",6:"BUFFER_OUT",7:"+12V",8:"NC"},u6
assert by["J_PWR"]=={1:"+12V",2:"PWR_0V",3:"-12V"}
assert {f"TP{i}" for i in range(1,7)} <= set(by)
assert [by[f"TP{i}"][1] for i in range(1,7)]==["+12V","PWR_0V","-12V","AGND","BUFFER_OUT","OUTPUT"]
assert set(by["J_SEL"])==set(range(1,10)), by["J_SEL"]
expected_outputs=[]
for k in range(1,9):
    slot=(k+1)//2
    kind="TWIN" if k%2 else "BASSMAN"
    expected_outputs.append(f"S{slot}_{kind}_OUT")
assert [by["J_SEL"][k] for k in range(1,9)]==expected_outputs
assert by["J_SEL"][9]=="OUTPUT"
assert len(set(expected_outputs))==8
assert all(by[f"J_SLOT{slot}"][pad]=="BUFFER_OUT" for slot in range(1,5) for pad in (4,6))
assert len({by[f"J_SLOT{slot}"][pad] for slot in range(1,5) for pad in (5,7)})==8
print("PASS: four 16-pad slot maps; active rails/AGND consistent; opposing face NC.")
print("PASS: all eight Twin/Bassman inputs share BUFFER_OUT; eight module outputs remain isolated.")
print("PASS: J_SEL is 1P8T output-only mapping (8 throws + OUTPUT common).")
print("PASS: U6, J_PWR and test-point nets map consistently.")
print("OPEN: selector switch/harness order code and edge connector mechanics remain provisional.")
