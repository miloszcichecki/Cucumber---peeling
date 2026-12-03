#!/usr/bin/env python3
"""Locate the PNP/NPN load-line crossover with a fine PNP base-divider sweep."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
OUT = ROOT / "build" / "v1r_c5_pnp_loadline_crossover"
VALUES = (115e3, 116e3, 117e3, 118e3, 119e3, 120e3, 121e3, 122e3, 123e3, 124e3)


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
    changes = {
        "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B 340k",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "R_PLOAD_BTOP PLOAD_FEED PLOAD_B 40.5k",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "R_PLOAD_BBOT PLOAD_B 0 __R_PLOAD_BBOT__",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E 2.5k",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 1.3meg",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
    }
    for old, new in changes.items():
        if old not in prefix:
            raise SystemExit(f"Missing expected fixture line: {old}")
        prefix = prefix.replace(old, new)
    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    qold = "Q_NLOAD PN1 NLOAD_BASE NLOAD_E " + npn
    if qold not in prefix:
        raise SystemExit("Missing original Q_NLOAD")
    prefix = prefix.replace(qold, "Q_NLOAD NLOAD_C NLOAD_BASE NLOAD_E " + npn)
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
echo === C5 PNP LOADLINE CROSSOVER R_BBOT=__R_PLOAD_BBOT__ ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_E) v(NLOAD_BASE) v(NLOAD_E) v(NLOAD_C) v(NCAS_B)
print @Q_PLOAD[ic] @Q_NLOAD[ic] @Q_NCAS[ic] @Q_PLOAD_COMP1[ic]
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
let PLOAD_VBC = v(PN1)-v(PLOAD_B)
let NLOAD_VCE = v(NLOAD_C)-v(NLOAD_E)
let NLOAD_VCB = v(NLOAD_C)-v(NLOAD_BASE)
let NCAS_VCE = v(PN1)-v(NLOAD_C)
let NCAS_VCB = v(PN1)-v(NCAS_B)
print PLOAD_VEC PLOAD_VBC NLOAD_VCE NLOAD_VCB NCAS_VCE NCAS_VCB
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
    for value in VALUES:
        label = f"{value/1e3:.0f}K"
        (OUT / f"C5_LOADLINE_{label}.cir").write_text(
            prefix.replace("__R_PLOAD_BBOT__", f"{value:.1f}")
        )
    print(f"Generated {len(VALUES)} PNP/NPN load-line crossover decks")


if __name__ == "__main__":
    main()
