#!/usr/bin/env python3
"""Generate a bounded coordinated NPN/PNP nominal search for C4 V1Q."""
from itertools import product
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1q_c4"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
TEMPS = (0, 27, 50)
NPN_BASE_TOP_KOHM = (320, 340, 360, 380)
NPN_EMITTER_OHM = (560, 620, 680, 740)
PNP_BASE_TOP_KOHM = (37.5, 38.5, 39.5, 40.5, 41.5)
PNP_EMITTER_OHM = (2600, 2700, 2800, 2900, 3000)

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
    for temp, nb, ne, pb, pe in product(
        TEMPS, NPN_BASE_TOP_KOHM, NPN_EMITTER_OHM,
        PNP_BASE_TOP_KOHM, PNP_EMITTER_OHM
    ):
        deck = prefix.replace(".temp 27", f".temp {temp}")
        deck = deck.replace("R_NLOAD_BTOP VP NLOAD_B 230k",
                            f"R_NLOAD_BTOP VP NLOAD_B {nb}k")
        deck = deck.replace("R_NLOAD_BBOT NLOAD_B 0 100k",
                            "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k")
        deck = deck.replace("R_NLOAD_E NLOAD_E KA 1k",
                            f"R_NLOAD_E NLOAD_E KA {ne}")
        deck = deck.replace("R_PLOAD_BTOP VP PLOAD_B 68k",
                            f"R_PLOAD_BTOP PLOAD_FEED PLOAD_B {pb:.1f}k")
        deck = deck.replace("R_PLOAD_E VP PLOAD_E 3.95k",
                            f"R_PLOAD_E VP PLOAD_E {pe}")
        deck = deck.replace("R_PN1_PULLUP VP PN1 1meg",
                            "R_PN1_PULLUP VP PN1 1.30meg")
        deck = deck.replace("R_RP RP_MID KA 61.7k",
                            "R_RP RP_MID KA 65.1k")
        deck += f"""
* C4 V1Q coordinated nominal search; retain the V1O/V1P compensation topology.
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C4Q T={temp}C N_RB={nb}k N_RE={ne} P_RB={pb:.1f}k P_RE={pe}R ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_FEED) v(PLOAD_E) v(NLOAD_BASE) v(NLOAD_E)
print @Q_NLOAD[ic] @Q_PLOAD[ic]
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
        name = f"C4Q_T{temp}_NB{nb}_NE{ne}_PB{int(round(pb*10)):03d}_PE{pe}"
        (OUT / f"{name}.cir").write_text(deck)
        count += 1
    print(f"Generated {count} C4 V1Q coordinated nominal decks")

if __name__ == "__main__":
    main()
