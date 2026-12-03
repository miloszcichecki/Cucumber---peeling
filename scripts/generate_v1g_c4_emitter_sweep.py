#!/usr/bin/env python3
"""Refine C4 NPN emitter resistance at the V1F collector and AC-load settings."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1g_c4"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
EMITTERS = (511, 512, 513, 514, 515)

def model_name(path, kind):
    txt = path.read_text(errors="replace")
    m = re.search(rf"(?im)^\s*\.model\s+(\S+)\s+{kind}\b", txt)
    if not m:
        raise SystemExit(f"Missing {kind} model in {path}")
    return m.group(1)

def main():
    base = BASE.read_text()
    base = base.replace("__NPN_MODEL__", model_name(MODEL_DIR / "2N5088.LIB", "npn"))
    base = base.replace("__PNP_MODEL__", model_name(MODEL_DIR / "2N5087.LIB", "pnp"))
    prefix = base[:base.index("* V2B input boundary")]
    OUT.mkdir(parents=True, exist_ok=True)
    for idx, emitter in enumerate(EMITTERS):
        deck = prefix.replace("R_NLOAD_BTOP VP NLOAD_B 230k",
                             "R_NLOAD_BTOP VP NLOAD_B 309k")
        deck = deck.replace("R_NLOAD_E NLOAD_E KA 1k",
                            f"R_NLOAD_E NLOAD_E KA {emitter}")
        deck = deck.replace("R_PN1_PULLUP VP PN1 1meg",
                            "R_PN1_PULLUP VP PN1 1.30meg")
        deck = deck.replace("R_RP RP_MID KA 61.7k",
                            "R_RP RP_MID KA 65.1k")
        deck += f"""
* C4 V1G emitter-bias refinement; isolated nominal test fixture.
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C4G RE={emitter} ===
print v(KA) v(PN1) v(NLOAD_BASE) v(NLOAD_E)
print @Q_NLOAD[ic] @Q_PLOAD[ic]
let NLOAD_VCE = v(PN1)-v(NLOAD_E)
print NLOAD_VCE
ac dec 100 10 100k
let ZKA_VEC = (v(PN1)-v(KA))/1m
let ZKA_MAG = mag(ZKA_VEC)
let ZKA_PHASE = ph(ZKA_VEC)
meas ac ZKA_100 FIND ZKA_MAG AT=100
meas ac ZKA_1K FIND ZKA_MAG AT=1k
meas ac ZKA_1K_PHASE FIND ZKA_PHASE AT=1k
meas ac ZKA_10K FIND ZKA_MAG AT=10k
meas ac ZKA_10K_PHASE FIND ZKA_PHASE AT=10k
quit
.endc
.end
"""
        (OUT / f"C4G_{idx:02d}.cir").write_text(deck)
    print(f"Generated {len(EMITTERS)} C4 V1G emitter-bias decks")

if __name__ == "__main__":
    main()
