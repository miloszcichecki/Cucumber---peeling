#!/usr/bin/env python3
"""Fine-grid C4 V1O nominal search around the sensitive PNP divider corner."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1o_c4"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
PNP_BASE_TOP_KOHM = tuple(round(38.0 + 0.1 * i, 1) for i in range(11))
PNP_EMITTER_OHM = (2700, 2750, 2800, 2850, 2900)
TEMPS = (0, 27, 50)

def model_name(path, kind):
    txt = path.read_text(errors="replace")
    m = re.search(rf"(?im)^\s*\.model\s+(\S+)\s+{kind}\b", txt)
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
        for pnp_top in PNP_BASE_TOP_KOHM:
            for pnp_emitter in PNP_EMITTER_OHM:
                deck = prefix.replace(".temp 27", f".temp {temp}")
                deck = deck.replace("R_NLOAD_BTOP VP NLOAD_B 230k",
                                    "R_NLOAD_BTOP VP NLOAD_B 360k")
                deck = deck.replace("R_NLOAD_BBOT NLOAD_B 0 100k",
                                    "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k")
                deck = deck.replace("R_NLOAD_E NLOAD_E KA 1k",
                                    "R_NLOAD_E NLOAD_E KA 515")
                deck = deck.replace("R_PLOAD_BTOP VP PLOAD_B 68k",
                                    f"R_PLOAD_BTOP PLOAD_FEED PLOAD_B {pnp_top:.1f}k")
                deck = deck.replace("R_PLOAD_E VP PLOAD_E 3.95k",
                                    f"R_PLOAD_E VP PLOAD_E {pnp_emitter}")
                deck = deck.replace("R_PN1_PULLUP VP PN1 1meg",
                                    "R_PN1_PULLUP VP PN1 1.30meg")
                deck = deck.replace("R_RP RP_MID KA 61.7k",
                                    "R_RP RP_MID KA 65.1k")
                deck += f"""
* C4 V1O fine nominal sweep; one upper-feed and one lower-return tracking junction.
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C4O T={temp}C PNP_RB={pnp_top:.1f}k PNP_RE={pnp_emitter}R ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_FEED) v(PLOAD_E) v(NLOAD_BASE) v(NLOAD_E)
print @Q_NLOAD[ic] @Q_PLOAD[ic] @Q_NLOAD_COMP[ic] @Q_PLOAD_COMP1[ic]
let NLOAD_VCE = v(PN1)-v(NLOAD_E)
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
print NLOAD_VCE PLOAD_VEC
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
                name = f"C4O_T{temp}_PB{int(round(pnp_top*10)):03d}_PE{pnp_emitter}"
                (OUT / f"{name}.cir").write_text(deck)
                count += 1
    print(f"Generated {count} C4 V1O fine-grid nominal decks")

if __name__ == "__main__":
    main()
