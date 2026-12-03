#!/usr/bin/env python3
"""Paired nominal search of candidate-D NPN mirror set current vs existing PN1 pull-up."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1r_c5_candidate_d_paired"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
NPN_SET = tuple(range(8400, 8510, 10))
PULLUP = (600000, 650000, 700000, 750000, 800000, 850000, 900000, 950000, 1000000)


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
        "R_NLOAD_BTOP VP NLOAD_B 230k": "* R_NLOAD_BTOP removed: physical NPN current mirror",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "* R_NLOAD_BBOT removed: physical NPN current mirror",
        "R_NLOAD_BSER NLOAD_B NLOAD_BASE 10k": "* R_NLOAD_BSER removed: legacy divider node unused",
        "C_NLOAD_BIAS NLOAD_B 0 10u": "* C_NLOAD_BIAS removed: legacy divider node unused",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E 2490",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "* R_PLOAD_BTOP removed: PNP current mirror drive",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "* R_PLOAD_BBOT removed: PNP current mirror drive",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 __PULLUP__",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
    }
    for old, new in replacements.items():
        if old not in prefix:
            raise SystemExit(f"Missing expected base fixture line: {old}")
        prefix = prefix.replace(old, new)
    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    old_p = f"Q_PLOAD PN1 PLOAD_B PLOAD_E {pnp}"
    old_n = f"Q_NLOAD PN1 NLOAD_BASE NLOAD_E {npn}"
    if old_p not in prefix or old_n not in prefix:
        raise SystemExit("Could not locate original PNP/NPN devices")
    prefix = prefix.replace(old_p, f"Q_PLOAD PN1 PLOAD_BIAS PLOAD_E {pnp}")
    prefix = prefix.replace(old_n, f"Q_NLOAD PN1 NLOAD_BIAS NLOAD_E {npn}")
    prefix += f"""
R_PLOAD_REF_E VP PLOAD_REF_E 2.5k
Q_PLOAD_REF PLOAD_BIAS PLOAD_BIAS PLOAD_REF_E {pnp}
R_PLOAD_SET PLOAD_BIAS 0 8.2k
R_NLOAD_REF_E NLOAD_REF_E KA 620
Q_NLOAD_REF NLOAD_BIAS NLOAD_BIAS NLOAD_REF_E {npn}
R_NLOAD_SET VP NLOAD_BIAS __NPN_SET__
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
set numdgt=12
op
echo === C5 D PAIRED NPN_SET=__NPN_SET__ PULLUP=__PULLUP__ ===
print v(KA) v(PN1) v(PLOAD_BIAS) v(PLOAD_E) v(PLOAD_REF_E) v(NLOAD_BIAS) v(NLOAD_E) v(NLOAD_REF_E)
print @Q_PLOAD[ic] @Q_PLOAD_REF[ic] @Q_NLOAD[ic] @Q_NLOAD_REF[ic]
let PNP_VEC = v(PLOAD_E)-v(PN1)
let PNP_VBC = v(PLOAD_BIAS)-v(PN1)
let NPN_VCE = v(PN1)-v(NLOAD_E)
let NPN_VCB = v(PN1)-v(NLOAD_BIAS)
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
    for rset in NPN_SET:
        for pull in PULLUP:
            deck = prefix.replace("R_NLOAD_SET VP NLOAD_BIAS __NPN_SET__", f"R_NLOAD_SET VP NLOAD_BIAS {rset}")
            deck = deck.replace("R_PN1_PULLUP VP PN1 __PULLUP__", f"R_PN1_PULLUP VP PN1 {pull}")
            deck = deck.replace("__NPN_SET__", str(rset)).replace("__PULLUP__", str(pull))
            (OUT / f"C5_D_PAIR_NS{rset}_PU{pull}.cir").write_text(deck)
            count += 1
    print(f"Generated {count} candidate-D paired nominal cases")


if __name__ == "__main__":
    main()
