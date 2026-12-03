#!/usr/bin/env python3
"""Generate 192 independent +/-1% corners for the selected V1Q C4 nominal candidate."""
from itertools import product
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1r_c4"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
TEMPS = (0, 27, 50)
# Best V1Q coordinated nominal candidate; each resistor is independently +/-1%.
NPN_BASE_TOP = 340_000.0
NPN_EMITTER = 620.0
PNP_BASE_TOP = 40_500.0
PNP_EMITTER = 2_900.0
PN1_PULLUP = 1_300_000.0
AC_SHUNT = 65_100.0

def model_name(path, kind):
    txt = path.read_text(errors="replace")
    m = re.search(rf"(?im)^\\s*\\.model\\s+(\\S+)\\s+{kind}\\b", txt)
    if not m:
        raise SystemExit(f"Missing {kind} model in {path}")
    return m.group(1)

def main():
    base = BASE.read_text()
    npn = model_name(MODEL_DIR / "2N5088.LIB", "npn")
    pnp = model_name(MODEL_DIR / "2N5087.LIB", "pnp")
    base = base.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    prefix = base[:base.index("* V2B input boundary")]
    OUT.mkdir(parents=True, exist_ok=True)
    count = 0
    for temp in TEMPS:
        for bits in product((0, 1), repeat=6):
            nrb, nre, prb, pre, pull, shunt = bits
            vals = {
                "nrb": NPN_BASE_TOP * (1.01 if nrb else 0.99),
                "nre": NPN_EMITTER * (1.01 if nre else 0.99),
                "prb": PNP_BASE_TOP * (1.01 if prb else 0.99),
                "pre": PNP_EMITTER * (1.01 if pre else 0.99),
                "pull": PN1_PULLUP * (1.01 if pull else 0.99),
                "shunt": AC_SHUNT * (1.01 if shunt else 0.99),
            }
            deck = prefix.replace(".temp 27", f".temp {temp}")
            deck = deck.replace("R_NLOAD_BTOP VP NLOAD_B 230k",
                                f"R_NLOAD_BTOP VP NLOAD_B {vals['nrb']/1000:.5f}k")
            deck = deck.replace("R_NLOAD_BBOT NLOAD_B 0 100k",
                                "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k")
            deck = deck.replace("R_NLOAD_E NLOAD_E KA 1k",
                                f"R_NLOAD_E NLOAD_E KA {vals['nre']:.4f}")
            deck = deck.replace("R_PLOAD_BTOP VP PLOAD_B 68k",
                                f"R_PLOAD_BTOP PLOAD_FEED PLOAD_B {vals['prb']/1000:.5f}k")
            deck = deck.replace("R_PLOAD_E VP PLOAD_E 3.95k",
                                f"R_PLOAD_E VP PLOAD_E {vals['pre']:.4f}")
            deck = deck.replace("R_PN1_PULLUP VP PN1 1meg",
                                f"R_PN1_PULLUP VP PN1 {vals['pull']/1e6:.5f}meg")
            deck = deck.replace("R_RP RP_MID KA 61.7k",
                                f"R_RP RP_MID KA {vals['shunt']/1000:.5f}k")
            deck += f"""
* V1R: selected V1Q nominal topology with independent +/-1% resistor corners.
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C4R T={temp}C N_RB={vals['nrb']:.4f} N_RE={vals['nre']:.4f} P_RB={vals['prb']:.4f} P_RE={vals['pre']:.4f} PULL={vals['pull']:.4f} SHUNT={vals['shunt']:.4f} ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_FEED) v(PLOAD_E) v(NLOAD_BASE) v(NLOAD_E)
print @Q_NLOAD[ic] @Q_PLOAD[ic] @Q_NLOAD_COMP[ic] @Q_PLOAD_COMP1[ic]
let NLOAD_VCE = v(PN1)-v(NLOAD_E)
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
print NLOAD_VCE PLOAD_VEC
ac dec 100 10 100k
let ZKA_VEC = (v(PN1)-v(KA))/1m
let ZKA_MAG = mag(ZKA_VEC)
let ZKA_PHASE = ph(ZKA_VEC)
meas ac ZKA_1K FIND ZKA_MAG AT=1k
quit
.endc
.end
"""
            name = f"C4R_T{temp}_N{nrb}{nre}_P{prb}{pre}_L{pull}_S{shunt}"
            (OUT / f"{name}.cir").write_text(deck)
            count += 1
    print(f"Generated {count} C4 V1R selected-nominal tolerance-corner decks")

if __name__ == "__main__":
    main()
