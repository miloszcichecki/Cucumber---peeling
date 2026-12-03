#!/usr/bin/env python3
"""Generate candidate-B decks: PNP current-mirror source + single NPN sink.

This is an isolated physical base-drive experiment. It does not modify C3/C4/C5.
The mirror set resistor is swept while the sink, KA fixture and measurement
definition are held fixed. All values are exploratory, not production picks.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
OUT = ROOT / "build" / "v1r_c5_candidate_b_pnp_mirror"
R_SET_VALUES_OHM = (7500, 7870, 8060, 8200, 8250, 8450, 8660, 8870, 9100)


def model_name(path, kind):
    text = path.read_text(errors="replace")
    match = re.search(
        r"(?im)^\s*\.model\s+(\S+)\s+" + re.escape(kind) + r"\b",
        text,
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
        "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B 340k",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E 2.5k",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "* R_PLOAD_BTOP removed: current-mirror drive",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "* R_PLOAD_BBOT removed: current-mirror drive",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 1.3meg",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
    }
    for old, new in replacements.items():
        if old not in prefix:
            raise SystemExit(f"Missing expected C3 fixture line: {old}")
        prefix = prefix.replace(old, new)

    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    old_q = f"Q_PLOAD PN1 PLOAD_B PLOAD_E {pnp}"
    if old_q not in prefix:
        raise SystemExit("Could not locate original PNP source")
    prefix = prefix.replace(old_q, f"Q_PLOAD PN1 PLOAD_BIAS PLOAD_E {pnp}")

    prefix += f"""
* Candidate B: matched physical PNP current mirror drives the high-side source.
* Reference and output devices use the same 2N5087 model and emitter resistance.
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
op
echo === C5 CANDIDATE B PNP CURRENT MIRROR / SINGLE NPN SINK ===
print v(KA) v(PN1) v(PLOAD_BIAS) v(PLOAD_E) v(PLOAD_REF_E)
print v(NLOAD_BASE) v(NLOAD_E)
print @Q_PLOAD[ic] @Q_PLOAD_REF[ic] @Q_NLOAD[ic] @Q_NLOAD_COMP[ic]
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
let PLOAD_VBC = v(PLOAD_BIAS)-v(PN1)
let NLOAD_VCE = v(PN1)-v(NLOAD_E)
let NLOAD_VCB = v(PN1)-v(NLOAD_BASE)
print PLOAD_VEC PLOAD_VBC NLOAD_VCE NLOAD_VCB
ac dec 100 10 100k
let ZKA_VEC = (v(PN1)-v(KA))/1m
let ZKA_MAG = mag(ZKA_VEC)
let ZKA_PHASE = ph(ZKA_VEC)
meas ac ZKA_100 FIND ZKA_MAG AT=100
meas ac ZKA_1K FIND ZKA_MAG AT=1k
meas ac ZKA_10K FIND ZKA_MAG AT=10k
meas ac ZKA_PHASE_1K FIND ZKA_PHASE AT=1k
tran 5u 20m 0 5u
wrdata artifacts/C5_CANDIDATE_B_TRAN.dat v(KA) v(PN1) v(PLOAD_BIAS)
quit
.endc
.end
"""

    OUT.mkdir(parents=True, exist_ok=True)
    for value in R_SET_VALUES_OHM:
        deck = prefix.replace(
            "R_PLOAD_SET PLOAD_BIAS 0 8.2k",
            f"R_PLOAD_SET PLOAD_BIAS 0 {value}",
        )
        deck_control = control.replace(
            "echo === C5 CANDIDATE B PNP CURRENT MIRROR / SINGLE NPN SINK ===",
            f"echo === C5 CANDIDATE B R_PLOAD_SET={value} OHM ===",
        ).replace(
            "artifacts/C5_CANDIDATE_B_TRAN.dat",
            f"artifacts/C5_CANDIDATE_B_RSET_{value}_TRAN.dat",
        )
        (OUT / f"C5_CANDIDATE_B_RSET_{value}.cir").write_text(deck + deck_control)
    print(f"Generated {len(R_SET_VALUES_OHM)} candidate-B PNP mirror decks")


if __name__ == "__main__":
    main()
