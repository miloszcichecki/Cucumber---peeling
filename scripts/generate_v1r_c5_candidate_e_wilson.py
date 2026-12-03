#!/usr/bin/env python3
"""Screen a three-transistor Wilson NPN current sink (candidate E)."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v1r_c5_candidate_e_wilson"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
NPN_SET = tuple(range(7800, 8910, 100))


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
        "R_NLOAD_BTOP VP NLOAD_B 230k": "* R_NLOAD_BTOP removed: Wilson sink candidate",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "* R_NLOAD_BBOT removed: Wilson sink candidate",
        "R_NLOAD_BSER NLOAD_B NLOAD_BASE 10k": "* R_NLOAD_BSER removed: legacy divider node unused",
        "C_NLOAD_BIAS NLOAD_B 0 10u": "* C_NLOAD_BIAS removed: legacy divider node unused",
        "R_NLOAD_E NLOAD_E KA 1k": "* R_NLOAD_E removed: Wilson emitter branches below",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E 2490",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "* R_PLOAD_BTOP removed: PNP current mirror drive",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "* R_PLOAD_BBOT removed: PNP current mirror drive",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 750k",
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
    prefix = prefix.replace(old_n, f"* Q_NLOAD replaced by three-transistor Wilson sink")
    prefix += f"""
* Existing high-side source: physical 2N5087 PNP current mirror.
R_PLOAD_REF_E VP PLOAD_REF_E 2.5k
Q_PLOAD_REF PLOAD_BIAS PLOAD_BIAS PLOAD_REF_E {pnp}
R_PLOAD_SET PLOAD_BIAS 0 8.2k

* Candidate E low-side sink: classical three-transistor NPN Wilson mirror.
* Q_NW_Q2 is diode-connected; Q_NW_Q1 senses the reference branch;
* Q_NW_Q3 is the output device and closes the Wilson feedback loop.
R_NW_E1 N_WILSON_E1 KA 620
R_NW_E2 N_WILSON_E2 KA 620
Q_NW_Q1 N_WILSON_H N_WILSON_B N_WILSON_E1 {npn}
Q_NW_Q2 N_WILSON_B N_WILSON_B N_WILSON_E2 {npn}
Q_NW_Q3 PN1 N_WILSON_H N_WILSON_B {npn}
R_NW_SET VP N_WILSON_H __NPN_SET__
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
set numdgt=12
op
echo === C5 CANDIDATE E WILSON RSET=__NPN_SET__ ===
print v(KA) v(PN1) v(PLOAD_BIAS) v(PLOAD_E) v(PLOAD_REF_E)
print v(N_WILSON_H) v(N_WILSON_B) v(N_WILSON_E1) v(N_WILSON_E2)
print @Q_PLOAD[ic] @Q_PLOAD_REF[ic]
print @Q_NW_Q1[ic] @Q_NW_Q1[ib] @Q_NW_Q2[ic] @Q_NW_Q2[ib] @Q_NW_Q3[ic] @Q_NW_Q3[ib]
let PNP_VEC = v(PLOAD_E)-v(PN1)
let PNP_VBC = v(PLOAD_BIAS)-v(PN1)
let NW_Q1_VCE = v(N_WILSON_H)-v(N_WILSON_E1)
let NW_Q1_VCB = v(N_WILSON_H)-v(N_WILSON_B)
let NW_Q2_VCE = v(N_WILSON_B)-v(N_WILSON_E2)
let NW_Q3_VCE = v(PN1)-v(N_WILSON_B)
let NW_Q3_VCB = v(PN1)-v(N_WILSON_H)
let PNP_PCE = abs(PNP_VEC*@Q_PLOAD[ic])
let NW_Q3_PCE = abs(NW_Q3_VCE*@Q_NW_Q3[ic])
print PNP_VEC PNP_VBC NW_Q1_VCE NW_Q1_VCB NW_Q2_VCE NW_Q3_VCE NW_Q3_VCB PNP_PCE NW_Q3_PCE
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
    for value in NPN_SET:
        deck = prefix.replace("R_NW_SET VP N_WILSON_H __NPN_SET__", f"R_NW_SET VP N_WILSON_H {value}")
        deck = deck.replace("__NPN_SET__", str(value))
        (OUT / f"C5_E_WILSON_SET_{value}.cir").write_text(deck)
    print(f"Generated {len(NPN_SET)} candidate-E Wilson sink decks")


if __name__ == "__main__":
    main()
