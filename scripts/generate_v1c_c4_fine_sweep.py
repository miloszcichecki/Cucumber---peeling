#!/usr/bin/env python3
"""Generate a fine C4 local sweep around the best V1B operating point."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1c_c4"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"

def model_name(path, kind):
    txt = path.read_text(errors="replace")
    match = re.search(rf"(?im)^\s*\.model\s+(\S+)\s+{kind}\b", txt)
    if not match:
        raise SystemExit(f"Missing {kind} model in {path}")
    return match.group(1)

def main():
    npn = MODEL_DIR / "2N5088.LIB"
    pnp = MODEL_DIR / "2N5087.LIB"
    base = BASE.read_text()
    base = base.replace("__NPN_MODEL__", model_name(npn, "npn"))
    base = base.replace("__PNP_MODEL__", model_name(pnp, "pnp"))
    prefix = base[:base.index("* V2B input boundary")]
    OUT.mkdir(parents=True, exist_ok=True)
    count = 0
    # Fine grid around V1B's best V1B point (310 kOhm / 510 Ohm).
    # These are diagnostic-only values; none is a production selection.
    for rb in range(306, 315):
        for re_ in range(505, 516):
            deck = prefix.replace("R_NLOAD_BTOP VP NLOAD_B 230k",
                                  f"R_NLOAD_BTOP VP NLOAD_B {rb}k")
            deck = deck.replace("R_NLOAD_E NLOAD_E KA 1k",
                                f"R_NLOAD_E NLOAD_E KA {re_}")
            deck += f"""
* C4 V1C fine-grid fixture; independent KA DC bias and differential AC injection.
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C4F RB={rb}k RE={re_} ===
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
            (OUT / f"C4F_RB{rb}_RE{re_}.cir").write_text(deck)
            count += 1
    print(f"Generated {count} C4 fine-grid decks in {OUT}")

if __name__ == "__main__":
    main()
