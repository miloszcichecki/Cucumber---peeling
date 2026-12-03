#!/usr/bin/env python3
"""Generate isolated DC-only candidate-B reference decks from the validated C4 V1O fixture."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1r_c5_arch_b_dc"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
TEMPS = (0, 27, 50)
EXPECTED = {
    "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B 360k",
    "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
    "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 515",
    "R_PLOAD_BTOP VP PLOAD_B 68k": "R_PLOAD_BTOP PLOAD_FEED PLOAD_B 38.6k",
    "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E 2800",
    "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 1.30meg",
    "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
}

def model_name(path, kind):
    match = re.search(r"(?im)^\s*\.model\s+(\S+)\s+" + re.escape(kind) + r"\b", path.read_text(errors="replace"))
    if not match:
        raise SystemExit(f"Missing {kind} model in {path}")
    return match.group(1)

def main():
    base = BASE.read_text()
    npn = model_name(MODEL_DIR / "2N5088.LIB", "npn")
    pnp = model_name(MODEL_DIR / "2N5087.LIB", "pnp")
    prefix = base[:base.index("* V2B input boundary")]
    for old, new in EXPECTED.items():
        if old not in prefix:
            raise SystemExit(f"Missing expected V1O base-fixture line: {old}")
        prefix = prefix.replace(old, new)
    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    prefix += f"""
* Candidate B: validated C4 V1O single-NPN sink; DC-only terminal audit.
* Preserve the two diode-connected 2N5088 compensation devices from V1O.
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
V_KA_BIAS KA 0 DC 2.1726 AC 0

.control
set noaskquit
set numdgt=12
op
echo === C5 ARCHITECTURE B DC REFERENCE T=__TEMP__C ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_FEED) v(PLOAD_E)
print v(NLOAD_BASE) v(NLOAD_E) v(NLOAD_BCOMP)
print @Q_PLOAD[ic] @Q_PLOAD[ib] @Q_PLOAD[ie]
print @Q_NLOAD[ic] @Q_NLOAD[ib] @Q_NLOAD[ie]
print @Q_PLOAD_COMP1[ic] @Q_NLOAD_COMP[ic]
let PNP_VEC = v(PLOAD_E)-v(PN1)
let PNP_VBC = v(PLOAD_B)-v(PN1)
let NPN_VCE = v(PN1)-v(NLOAD_E)
let NPN_VCB = v(PN1)-v(NLOAD_BASE)
let PNP_PCE = abs(PNP_VEC*@Q_PLOAD[ic])
let NPN_PCE = abs(NPN_VCE*@Q_NLOAD[ic])
print PNP_VEC PNP_VBC NPN_VCE NPN_VCB PNP_PCE NPN_PCE
quit
.endc
.end
"""
    OUT.mkdir(parents=True, exist_ok=True)
    for temp in TEMPS:
        deck = prefix.replace(".temp 27", f".temp {temp}").replace("__TEMP__", str(temp))
        (OUT / f"ARCH_B_DC_T{temp}.cir").write_text(deck)
    print(f"Generated {len(TEMPS)} isolated candidate-B DC audit decks")

if __name__ == "__main__":
    main()
