#!/usr/bin/env python3
"""Local paired nominal sweep for the C5 candidate-B PNP mirror / single-NPN sink.

This follows the earlier independent RSET and output-RE screens. It is an
isolated 27 C nominal search only; no value is production-selected here.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
OUT = ROOT / "build" / "v1r_c5_candidate_b_paired"
R_SET_VALUES = tuple(range(8200, 8250, 5))
R_OUTPUT_E_VALUES = (2490, 2495, 2500, 2505, 2510)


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
        "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B 340k",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E __R_OUT_E__",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "* R_PLOAD_BTOP removed: current-mirror drive",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "* R_PLOAD_BBOT removed: current-mirror drive",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 1.3meg",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
    }
    for old, new in replacements.items():
        if old not in prefix:
            raise SystemExit(f"Missing expected base fixture line: {old}")
        prefix = prefix.replace(old, new)
    prefix = prefix.replace("Q_PLOAD PN1 PLOAD_B __PLOAD_E__ __PNP_MODEL__", "Q_PLOAD PN1 PLOAD_BIAS PLOAD_E __PNP_MODEL__") if False else prefix
    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    old_q = f"Q_PLOAD PN1 PLOAD_B PLOAD_E {pnp}"
    if old_q not in prefix:
        raise SystemExit("Could not locate original PNP source")
    prefix = prefix.replace(old_q, f"Q_PLOAD PN1 PLOAD_BIAS PLOAD_E {pnp}")
    prefix += f"""
* Candidate B physical PNP mirror and single NPN sink.
R_PLOAD_REF_E VP PLOAD_REF_E 2.5k
Q_PLOAD_REF PLOAD_BIAS PLOAD_BIAS PLOAD_REF_E {pnp}
R_PLOAD_SET PLOAD_BIAS 0 8.2k
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m
"""
    control = """
.control
set noaskquit
set numdgt=12
op
echo === B_PAIRED RSET=__R_SET__ RE=__R_OUT_E__ ===
print v(KA) v(PN1) v(PLOAD_BIAS) v(PLOAD_E) v(PLOAD_REF_E) v(NLOAD_BASE) v(NLOAD_E)
print @Q_PLOAD[ic] @Q_PLOAD_REF[ic] @Q_NLOAD[ic]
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
meas ac ZKA_1K FIND ZKA_MAG AT=1k
meas ac ZKA_PHASE_1K FIND ZKA_PHASE AT=1k
quit
.endc
.end
"""
    OUT.mkdir(parents=True, exist_ok=True)
    count = 0
    for rset in R_SET_VALUES:
        for rout in R_OUTPUT_E_VALUES:
            deck = prefix.replace("R_PLOAD_SET PLOAD_BIAS 0 8.2k", f"R_PLOAD_SET PLOAD_BIAS 0 {rset}")
            deck = deck.replace("R_PLOAD_E VP PLOAD_E __R_OUT_E__", f"R_PLOAD_E VP PLOAD_E {rout}")
            ctl = control.replace("__R_SET__", str(rset)).replace("__R_OUT_E__", str(rout))
            (OUT / f"B_PAIR_RS{rset}_RE{rout}.cir").write_text(deck + ctl)
            count += 1
    print(f"Generated {count} paired candidate-B nominal decks")


if __name__ == "__main__":
    main()
