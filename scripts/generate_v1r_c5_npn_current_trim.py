#!/usr/bin/env python3
"""Fine NPN sink-current trim with fixed PNP source and cascode bias."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
OUT = ROOT / "build" / "v1r_c5_npn_current_trim"

# Fine sweep around the corrected C5 fixture. All PNP and cascode values stay fixed.
R_NLOAD_BTOP_VALUES = (339500.0, 339700.0, 339900.0, 340000.0, 340100.0, 340300.0, 340500.0)


def model_name(path, kind):
    txt = path.read_text(errors="replace")
    match = re.search(
        r"(?im)^\s*\.model\s+(\S+)\s+" + re.escape(kind) + r"\b",
        txt,
    )
    if not match:
        raise SystemExit(f"Missing {kind} model in {path}")
    return match.group(1)


def main():
    base = BASE.read_text()
    npn = model_name(MODEL_DIR / "2N5088.LIB", "npn")
    pnp = model_name(MODEL_DIR / "2N5087.LIB", "pnp")
    prefix = base[:base.index("* V2B input boundary")]

    replacements = {
        "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B __R_NLOAD_BTOP__",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "R_PLOAD_BTOP PLOAD_FEED PLOAD_B 40.5k",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "R_PLOAD_BBOT PLOAD_B 0 124k",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E 2.5k",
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
        raise SystemExit("Could not locate original Q_NLOAD; refusing to emit changed deck")
    prefix = prefix.replace(old_q, "Q_NLOAD NLOAD_C NLOAD_BASE NLOAD_E " + npn)
    prefix += f"""
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
R_NCAS_BTOP VP NCAS_B 100k
R_NCAS_BBOT NCAS_B 0 49.9k
Q_NCAS PN1 NCAS_B NLOAD_C {npn}

V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C5 NPN CURRENT TRIM R_NLOAD_BTOP=__R_NLOAD_BTOP__ ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_E) v(NLOAD_B) v(NLOAD_BASE) v(NLOAD_E) v(NLOAD_C) v(NCAS_B)
print @Q_PLOAD[ic] @Q_NLOAD[ic] @Q_NCAS[ic] @Q_PLOAD_COMP1[ic] @Q_NLOAD_COMP[ic]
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

    OUT.mkdir(parents=True, exist_ok=True)
    for value in R_NLOAD_BTOP_VALUES:
        label = f"{value / 1e3:.1f}K".replace(".", "p")
        deck = prefix.replace("__R_NLOAD_BTOP__", f"{value:.1f}")
        (OUT / f"C5_NPN_TRIM_{label}.cir").write_text(deck)
    print(f"Generated {len(R_NLOAD_BTOP_VALUES)} fine NPN-current trim decks")


if __name__ == "__main__":
    main()
