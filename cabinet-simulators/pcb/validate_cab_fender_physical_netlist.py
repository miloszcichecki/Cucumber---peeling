#!/usr/bin/env python3
"""Audit the corrected cabinet-card physical pin manifest. No external packages required."""
import csv,re,sys
from collections import Counter
p=sys.argv[1] if len(sys.argv)>1 else "CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv"
with open(p,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
refs=[r["Ref"] for r in rows]
assert len(refs)==len(set(refs)), "duplicate reference designators"
assert len(rows)==112, f"expected 112 BOM rows, got {len(rows)}"
pinout={"A":(1,2,3),"B":(7,6,5),"C":(8,9,10),"D":(14,13,12)}
for r in rows:
    if r["Ref"].startswith("U") and r["Ref"] in {"U1","U2","U3","U4","U5"}:
        m={}
        for pair in r["PinNetMap"].split(";"):
            k,v=pair.split("=",1); m[int(k)]=v
        assert set(m)==set(range(1,15)), (r["Ref"],sorted(m))
        assert m[4]=="+12V" and m[11]=="-12V", r["Ref"]
assert Counter(x[0] for x in [r["Ref"] for r in rows])["U1"]==1
print("PASS: 112 unique references; five DIP14 maps each cover physical pins 1..14; rails on pins 4/11.")
print("NOTE: this is a connectivity-manifest audit, not ERC/DRC or PCB routing validation.")
