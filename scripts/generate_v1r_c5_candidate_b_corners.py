#!/usr/bin/env python3
"""Generate 768 independent +/-1% resistor/temperature corners for candidate B."""
from itertools import product
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1r_c5_candidate_b_corners"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
TEMPS = (0, 27, 50)
NOMINAL = {
    "nrb": 341000.0,
    "nrbottom": 100000.0,
    "nre": 620.0,
    "pout": 2490.0,
    "pref": 2500.0,
    "pset": 8200.0,
    "pull": 1_000_000.0,
    "shunt": 65_100.0,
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
    replacements = {
        "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B __NRB__",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP __NRBB__",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA __NRE__",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E __POUT__",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "* R_PLOAD_BTOP removed: current-mirror drive",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "* R_PLOAD_BBOT removed: current-mirror drive",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 __PULL__",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA __SHUNT__",
    }
    for old, new in replacements.items():
        if old not in prefix:
            raise SystemExit(f"Missing expected base fixture line: {old}")
        prefix = prefix.replace(old, new)
    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    old_q = f"Q_PLOAD PN1 PLOAD_B PLOAD_E {pnp}"
    if old_q not in prefix:
        raise SystemExit("Could not locate original PNP source")
    prefix = prefix.replace(old_q, f"Q_PLOAD PN1 PLOAD_BIAS PLOAD_E {pnp}")
    prefix += f"""
R_PLOAD_REF_E VP PLOAD_REF_E __PREF__
Q_PLOAD_REF PLOAD_BIAS PLOAD_BIAS PLOAD_REF_E {pnp}
R_PLOAD_SET PLOAD_BIAS 0 __PSET__
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
set numdgt=12
op
echo === B_CORNER T=__TEMP__ BITS=__BITS__ ===
print v(KA) v(PN1) v(PLOAD_BIAS) v(PLOAD_E) v(PLOAD_REF_E) v(NLOAD_BASE) v(NLOAD_E)
print @Q_PLOAD[ic] @Q_PLOAD[ib] @Q_PLOAD_REF[ic] @Q_NLOAD[ic] @Q_NLOAD[ib]
let PNP_VEC = v(PLOAD_E)-v(PN1)
let PNP_VBC = v(PLOAD_BIAS)-v(PN1)
let NPN_VCE = v(PN1)-v(NLOAD_E)
let NPN_VCB = v(PN1)-v(NLOAD_BASE)
let PNP_PCE = abs(PNP_VEC*@Q_PLOAD[ic])
let NPN_PCE = abs(NPN_VCE*@Q_NLOAD[ic])
print PNP_VEC PNP_VBC NPN_VCE NPN_VCB PNP_PCE NPN_PCE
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
    count = 0
    keys = tuple(NOMINAL)
    for temp in TEMPS:
        for bits in product((0, 1), repeat=len(keys)):
            vals = {key: NOMINAL[key] * (1.01 if bit else 0.99) for key, bit in zip(keys, bits)}
            deck = prefix
            tokens = {
                "__NRB__": f"{vals['nrb']:.2f}",
                "__NRBB__": f"{vals['nrbottom']:.2f}",
                "__NRE__": f"{vals['nre']:.4f}",
                "__POUT__": f"{vals['pout']:.4f}",
                "__PREF__": f"{vals['pref']:.4f}",
                "__PSET__": f"{vals['pset']:.4f}",
                "__PULL__": f"{vals['pull']:.2f}",
                "__SHUNT__": f"{vals['shunt']:.4f}",
            }
            for token, value in tokens.items():
                deck = deck.replace(token, value)
            bit_label = "".join(str(b) for b in bits)
            deck = deck.replace(".temp 27", f".temp {temp}").replace("__TEMP__", str(temp)).replace("__BITS__", bit_label)
            (OUT / f"B_CORNER_T{temp}_B{bit_label}.cir").write_text(deck)
            count += 1
    print(f"Generated {count} independent resistor/temperature corner decks")


if __name__ == "__main__":
    main()
