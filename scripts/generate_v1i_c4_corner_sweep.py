#!/usr/bin/env python3
"""Generate 48 C4 resistor-tolerance / temperature corner decks."""
from itertools import product
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1i_c4"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"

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
    count = 0
    for temp in (0, 27, 50):
        for b, e, p, s in product((0, 1), repeat=4):
            rb = 309.0 * (1.01 if b else 0.99)
            re_ = 515.0 * (1.01 if e else 0.99)
            pull = 1.30 * (1.01 if p else 0.99)
            shunt = 65.1 * (1.01 if s else 0.99)
            deck = prefix.replace(".temp 27", f".temp {temp}")
            deck = deck.replace("R_NLOAD_BTOP VP NLOAD_B 230k",
                                f"R_NLOAD_BTOP VP NLOAD_B {rb:.2f}k")
            deck = deck.replace("R_NLOAD_E NLOAD_E KA 1k",
                                f"R_NLOAD_E NLOAD_E KA {re_:.3f}")
            deck = deck.replace("R_PN1_PULLUP VP PN1 1meg",
                                f"R_PN1_PULLUP VP PN1 {pull:.3f}meg")
            deck = deck.replace("R_RP RP_MID KA 61.7k",
                                f"R_RP RP_MID KA {shunt:.3f}k")
            deck += f"""
* C4 V1I resistor-tolerance and temperature corner; isolated local fixture.
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C4I T={temp} RB={rb:.2f}k RE={re_:.3f} RP={pull:.3f}meg SHUNT={shunt:.3f}k ===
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
            name = f"C4I_T{temp}_B{b}_E{e}_P{p}_S{s}"
            (OUT / f"{name}.cir").write_text(deck)
            count += 1
    print(f"Generated {count} C4 V1I corner decks")

if __name__ == "__main__":
    main()
