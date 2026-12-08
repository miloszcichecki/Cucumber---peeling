#!/usr/bin/env python3
"""Validate MAINBOARD pad-level net isolation and selector throw mapping."""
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
    expected={1:"+12V",2:"-12V",3:"PWR_0V",4:f"S{slot}_TWIN_IN",5:f"S{slot}_TWIN_OUT",
              6:f"S{slot}_BASSMAN_IN",7:f"S{slot}_BASSMAN_OUT",8:"AGND"}
    assert {k:m[k] for k in expected}==expected, (ref,m)
    assert all(m[k]=="NC" for k in range(9,17)), (ref,m)

u6=by["U6"]
assert u6=={1:"NC",2:"BUFFER_OUT",3:"INPUT",4:"-12V",5:"NC",6:"BUFFER_OUT",7:"+12V",8:"NC"},u6
assert by["J_PWR"]=={1:"+12V",2:"PWR_0V",3:"-12V"}
assert {f"TP{i}" for i in range(1,7)} <= set(by)
assert [by[f"TP{i}"][1] for i in range(1,7)]==["+12V","PWR_0V","-12V","AGND","BUFFER_OUT","OUTPUT"]
assert by["J_SEL"][1]=="BUFFER_OUT" and by["J_SEL"][10]=="OUTPUT"
expected_inputs=[]
expected_outputs=[]
for k in range(1,9):
    slot=(k+1)//2
    kind="TWIN" if k%2 else "BASSMAN"
    expected_inputs.append(f"S{slot}_{kind}_IN")
    expected_outputs.append(f"S{slot}_{kind}_OUT")
assert [by["J_SEL"][k] for k in range(2,10)]==expected_inputs
assert [by["J_SEL"][k] for k in range(11,19)]==expected_outputs
assert len(set(expected_inputs))==8 and len(set(expected_outputs))==8
assert not set(expected_inputs)&set(expected_outputs)
print("PASS: four 16-pad slot maps; active rails/AGND consistent; opposing face NC.")
print("PASS: eight isolated slot-specific inputs and outputs; Pole 1/2 throw maps match 2P8T.")
print("PASS: U6, J_PWR and selector commons mapped consistently.")
print("OPEN: connector pin numbering/mechanics and selector switch/harness part remain provisional.")
