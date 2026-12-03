#!/usr/bin/env python3
"""Targeted PNP compliance/headroom isolation for the V1R C5 cascode."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
OUT = ROOT / "build" / "v1r_c5_pnp_compliance"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"

# Paired values approximately preserve PNP VEB and current while increasing
# emitter voltage (and therefore PNP VEC) at the same collector operating point.
CASES = (
    ("BASELINE", 2870.0, 100000.0, 49900.0),
    ("HEADROOM_1", 2500.0, 124000.0, 49900.0),
    ("HEADROOM_2", 2200.0, 145000.0, 49900.0),
    ("BALANCED_48K", 2500.0, 124000.0, 48000.0),
    ("BALANCED_47K", 2500.0, 124000.0, 47000.0),
    ("BALANCED_46K", 2500.0, 124000.0, 46000.0),
)

def model_name(path, kind):
    txt = path.read_text(errors="replace")
    m = re.search(r"(?im)^\s*\.model\s+(\S+)\s+" + re.escape(kind) + r"\b", txt)
    if not m:
        raise SystemExit(f"Missing {kind} model in {path}")
    return m.group(1)

def main():
    base = BASE.read_text()
    npn = model_name(MODEL_DIR / "2N5088.LIB", "npn")
    pnp = model_name(MODEL_DIR / "2N5087.LIB", "pnp")
    prefix = base[:base.index("* V2B input boundary")]

    replacements = {
        "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B 340k",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "R_PLOAD_BTOP PLOAD_FEED PLOAD_B 40.5k",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 1.3meg",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
    }
    for old_line, new_line in replacements.items():
        if old_line not in prefix:
            raise SystemExit(f"Missing expected C3 fixture line: {old_line}")
        prefix = prefix.replace(old_line, new_line)

    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    old_q = "Q_NLOAD PN1 NLOAD_BASE NLOAD_E " + npn
    if old_q not in prefix:
        raise SystemExit("Could not locate original Q_NLOAD line; refusing to emit a changed deck")
    prefix = prefix.replace(old_q, "Q_NLOAD NLOAD_C NLOAD_BASE NLOAD_E " + npn)
    prefix += f"""
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
"""

    OUT.mkdir(parents=True, exist_ok=True)
    for label, rpe, rpb, rncasb in CASES:
        deck = prefix.replace("R_PLOAD_E VP PLOAD_E 3.95k", f"R_PLOAD_E VP PLOAD_E {rpe:.1f}")
        deck = deck.replace("R_PLOAD_BBOT PLOAD_B 0 100k", f"R_PLOAD_BBOT PLOAD_B 0 {rpb:.1f}")
        deck += f"""
* C5 PNP compliance isolation; NPN cascode bias remains unchanged.
R_NCAS_BTOP VP NCAS_B 100k
R_NCAS_BBOT NCAS_B 0 {rncasb:.1f}
Q_NCAS PN1 NCAS_B NLOAD_C {npn}

V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C5 PNP COMPLIANCE {label} RPE={rpe:.1f} RPB={rpb:.1f} RNCASB={rncasb:.1f} ===
print v(KA) v(PN1) v(PLOAD_FEED) v(PLOAD_B) v(PLOAD_E) v(NLOAD_BASE) v(NLOAD_E) v(NLOAD_C) v(NCAS_B)
print @Q_PLOAD[ic] @Q_NLOAD[ic] @Q_NCAS[ic] @Q_NLOAD_COMP[ic] @Q_PLOAD_COMP1[ic]
let PLOAD_VEB = v(PLOAD_E)-v(PLOAD_B)
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
let NLOAD_VCE = v(NLOAD_C)-v(NLOAD_E)
let NCAS_VCE = v(PN1)-v(NLOAD_C)
print PLOAD_VEB PLOAD_VEC NLOAD_VCE NCAS_VCE
ac dec 100 10 100k
let ZKA_VEC = (v(PN1)-v(KA))/1m
let ZKA_MAG = mag(ZKA_VEC)
let ZKA_PHASE = ph(ZKA_VEC)
meas ac ZKA_100 FIND ZKA_MAG AT=100
meas ac ZKA_1K FIND ZKA_MAG AT=1k
meas ac ZKA_10K FIND ZKA_MAG AT=10k
meas ac ZKA_PHASE_1K FIND ZKA_PHASE AT=1k
quit
.endc
.end
"""
        (OUT / f"C5_PNP_{label}.cir").write_text(deck)
    print(f"Generated {len(CASES)} targeted PNP compliance decks")

if __name__ == "__main__":
    main()
