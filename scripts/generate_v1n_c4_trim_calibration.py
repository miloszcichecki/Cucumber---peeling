#!/usr/bin/env python3
"""Evaluate two THT trim elements for fixed 27 C calibration and 0/27/50 C stability."""
# Revision trigger: launch the first V1N trim-calibration CI matrix.
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1n_c4"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
NPN_TRIM_KOHM = tuple(range(0, 21, 2))
PNP_TRIM_KOHM = tuple(range(0, 11, 1))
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
        for ntrim in NPN_TRIM_KOHM:
            for ptrim in PNP_TRIM_KOHM:
                deck = prefix.replace(".temp 27", f".temp {temp}")
                ntrim_r = max(ntrim, 0.001)
                ptrim_r = max(ptrim, 0.001)
                deck = deck.replace("R_NLOAD_BTOP VP NLOAD_B 230k",
                                    f"R_NLOAD_BFIX VP NLOAD_BTRIM 350k\nR_NLOAD_BTRIM NLOAD_BTRIM NLOAD_B {ntrim_r:.3f}k")
                deck = deck.replace("R_NLOAD_BBOT NLOAD_B 0 100k",
                                    "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k")
                deck = deck.replace("R_NLOAD_E NLOAD_E KA 1k",
                                    "R_NLOAD_E NLOAD_E KA 515")
                deck = deck.replace("R_PLOAD_BTOP VP PLOAD_B 68k",
                                    f"R_PLOAD_BFIX PLOAD_FEED PLOAD_BTRIM 36k\nR_PLOAD_BTRIM PLOAD_BTRIM PLOAD_B {ptrim_r:.3f}k")
                deck = deck.replace("R_PLOAD_E VP PLOAD_E 3.95k",
                                    "R_PLOAD_E VP PLOAD_E 2800")
                deck = deck.replace("R_PN1_PULLUP VP PN1 1meg",
                                    "R_PN1_PULLUP VP PN1 1.30meg")
                deck = deck.replace("R_RP RP_MID KA 61.7k",
                                    "R_RP RP_MID KA 65.1k")
                deck += f"""
* C4 V1N THT calibration study: same trim settings at every temperature.
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C4N T={temp}C N_TRIM={ntrim}k P_TRIM={ptrim}k ===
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
                name = f"C4N_T{temp}_N{ntrim:02d}_P{ptrim:02d}"
                (OUT / f"{name}.cir").write_text(deck)
                count += 1
    print(f"Generated {count} C4 V1N two-trimmer calibration decks")

if __name__ == "__main__":
    main()
