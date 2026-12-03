#!/usr/bin/env python3
"""Generate minimal diagnostic-only NORMAL-channel removal impact AC decks.

The canonical R0.7 reference and existing AC fixtures are read-only. Each
fixture has both input signals AC-grounded and injects 1 A at MIX to measure
the connected mixer-node impedance while the original remaining stages stay
connected. Cases remove V1A, V1B, or both only in diagnostic copies.
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/normal-removal-impact/decks"
OUT = OUT if OUT.is_absolute() else ROOT / OUT
OUT.mkdir(parents=True, exist_ok=True)
DATA = OUT.parent / "data"
DATA.mkdir(parents=True, exist_ok=True)

SOURCE = ROOT / "tests/AB763_FULL_R0.7_NORMAL_AC_DIAG_R0.2.cir"
BASE = SOURCE.read_text()

def replace_once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        raise ValueError(f"{label}: expected exactly one occurrence, found {n}: {old}")
    return text.replace(old, new, 1)

def make_case(name, remove):
    text = BASE
    text = replace_once(
        text,
        "V_NORM_IN JN1 0 DC 0 AC 1 SIN(0 0.01 1000)",
        "V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)",
        name + " ground NORMAL stimulus",
    )
    text = replace_once(
        text,
        "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
        "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)\nI_MIX_TEST MIX 0 DC 0 AC 1",
        name + " add 1 A MIX impedance stimulus",
    )
    for section in remove:
        line = {
            "V1A": "X_V1A PN1 GN1 KN1 12AX7",
            "V1B": "X_V1B PN2 GN2 KA 12AX7",
        }[section]
        text = replace_once(text, line, "* REMOVED FOR DIAGNOSTIC ONLY: " + line, name + " remove " + section)
    text = replace_once(
        text,
        "ac dec 30 10 100k",
        "ac dec 50 20 20k",
        name + " AC sweep",
    )
    anchor = "ac dec 50 20 20k"
    measurements = """\nmeas ac MIXZ_100HZ FIND mag(v(MIX)) AT=100
meas ac MIXZ_1KHZ FIND mag(v(MIX)) AT=1k
meas ac MIXZ_10KHZ FIND mag(v(MIX)) AT=10k
meas ac MIXZPH_100HZ FIND vp(v(MIX)) AT=100
meas ac MIXZPH_1KHZ FIND vp(v(MIX)) AT=1k
meas ac MIXZPH_10KHZ FIND vp(v(MIX)) AT=10k"""
    text = replace_once(text, anchor, anchor + measurements, name + " MIX impedance measures")
    old_wr = "wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_NORMAL_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)"
    text = replace_once(
        text,
        old_wr,
        f"wrdata artifacts/normal-removal-impact/data/{name}.dat v(MIX)",
        name + " raw MIX impedance data",
    )
    op_anchor = "print v(A) v(B) v(C) v(D) v(BRAW) v(BIAS_RAW) v(NBIAS)"
    op_extra = """\nprint v(PN1) v(PN2) v(KA) v(PV2)
let I_V1A_DC = (v(D)-v(PN1))/100k
let I_V1B_DC = (v(D)-v(PN2))/100k
let I_KA_RES = v(KA)/820
print I_V1A_DC I_V1B_DC I_KA_RES"""
    text = replace_once(text, op_anchor, op_anchor + op_extra, name + " OP probes")
    text = f"* DIAGNOSTIC ONLY — NORMAL removal impact case {name}; canonical R0.7 unchanged.\n" + text
    deck = OUT / f"{name}.cir"
    deck.write_text(text)
    return {"name": name, "removed_triodes": list(remove), "deck": str(deck.relative_to(ROOT))}

manifest = [
    make_case("BASELINE_NORMAL_PRESENT", ()),
    make_case("V1A_REMOVED_ONLY", ("V1A",)),
    make_case("V1B_REMOVED_ONLY", ("V1B",)),
    make_case("NORMAL_V1A_V1B_REMOVED", ("V1A", "V1B")),
]
(OUT.parent / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(f"Generated {len(manifest)} diagnostic-only NORMAL-removal decks in {OUT}")
