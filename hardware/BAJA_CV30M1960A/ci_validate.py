#!/usr/bin/env python3
import csv, pathlib, re, sys, xml.etree.ElementTree as ET
root=pathlib.Path("hardware/BAJA_CV30M1960A")
register=root/"R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv"
inventory=root/"R043_MASTER_COMPONENT_INVENTORY_DRAFT.csv"
netfile=root/"BAJA_CV30M1960A_REGISTER_DERIVED_DRAFT.net"
errors=[]
with register.open(newline="") as f: rows=list(csv.DictReader(f))
with inventory.open(newline="") as f: inv=list(csv.DictReader(f))
keys=[(r.get("Reference"),r.get("Physical_Pin_or_Terminal")) for r in rows]
if len(keys)!=len(set(keys)): errors.append("Duplicate (reference,pin) endpoint")
if any(not r.get("Node","").strip() for r in rows): errors.append("Blank node assignment")
refs={r[0] for r in keys}
if len(rows)<160: errors.append(f"Unexpectedly low endpoint count: {len(rows)}")
if len(refs)<60: errors.append(f"Unexpectedly low reference count: {len(refs)}")
# Validate all project footprint files parse as balanced S-expressions.
for fp in (root/"BAJA_THT.pretty").glob("*.kicad_mod"):
    s=fp.read_text()
    depth=0; quoted=False; escaped=False
    for ch in s:
        if escaped: escaped=False; continue
        if ch=="\\" and quoted: escaped=True; continue
        if ch=='"': quoted=not quoted
        elif not quoted and ch=="(": depth+=1
        elif not quoted and ch==")":
            depth-=1
            if depth<0: errors.append(f"{fp}: extra closing paren"); break
    if depth or quoted: errors.append(f"{fp}: unbalanced S-expression")
# Check XML interchange export, endpoints, and MID node separation.
tree=ET.parse(netfile)
nets=tree.findall(".//net")
nodes={(n.attrib.get("ref"),n.attrib.get("pin")): net.attrib.get("name") for net in nets for n in net.findall("node")}
if len(nodes)!=len(rows): errors.append(f"Netlist endpoint count {len(nodes)} != register {len(rows)}")
if nodes.get(("R12","p1"))!="MID_POT_RIGHT" or nodes.get(("R12","p2"))!="MID_IN":
    errors.append("R12 is not MID_POT_RIGHT -> MID_IN in exported netlist")
if nodes.get(("R14","p1"))==nodes.get(("R12","p1")): errors.append("R14 starts at pot-right node; MID resistor split collapsed")
print(f"register endpoints={len(rows)} refs={len(refs)} inventory rows={len(inv)} net_count={len(nets)}")
print("footprints:", ", ".join(p.name for p in (root/"BAJA_THT.pretty").glob("*.kicad_mod")))
if errors:
    print("\n".join("ERROR: "+e for e in errors)); sys.exit(1)
print("PASS: structural checks only; this does NOT constitute electrical ERC or fabrication approval.")

# Verify corrected R045 board MID pad assignment and resistor pitch.
board=root/"BAJA_CV30M1960A_R045_THT_PLACEMENT.kicad_pcb"
if board.exists():
    b=board.read_text()
    m=re.search(r'\\(footprint "[^"]+"[\\s\\S]*?\\(fp_text reference "R12"[\\s\\S]*?\\n\\)', b)
    if not m or '(net 49 "MID_POT_RIGHT")' not in m.group(0):
        errors.append("R045 R12 pad 1 is not assigned to MID_POT_RIGHT")
    if '(net 49 "MID_POT_RIGHT")' not in b:
        errors.append("R045 MID_POT_RIGHT net declaration missing")
    if '(at 7.62 0)' not in b:
        errors.append("R045 DIN0207 7.62mm resistor pitch missing")
    if '(segment ' not in b:
        print("WARNING: R045 is placement-only: no copper segments; no fabrication copper can be exported.")
