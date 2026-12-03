#!/usr/bin/env python3
"""Generate the C5 candidate-C tracking-bias cascode deck.

The only intended topology change versus the corrected C5 fixture is replacing
the fixed cascode-base divider with a real PNP emitter-follower tracker.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
OUT = ROOT / "build" / "v1r_c5_tracking_cascode"
R_NLOAD_BTOP = 340000.0


def model_name(path, kind):
    text = path.read_text(errors="replace")
    match = re.search(
        r"(?im)^\\s*\\.model\\s+(\\S+)\\s+" + re.escape(kind) + r"\\b",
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
        "R_NLOAD_BTOP VP NLOAD_B 230k": f"R_NLOAD_BTOP VP NLOAD_B {R_NLOAD_BTOP:.1f}",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "R_PLOAD_BTOP PLOAD_FEED PLOAD_B 40.5k",
        "R_PLOAD_BBOT PLOAD_B 0 100k": "R_PLOAD_BBOT PLOAD_B 0 124k",
        "R_PLOAD_E VP PLOAD_E 3.95k": "R_PLOAD_E VP PLOAD_E 2.5k",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 1.3meg",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
    }
    for old, new in replacements.items():
        if old not in prefix:
            raise SystemExit(f"Missing expected C3 fixture line: {old}")
        prefix = prefix.replace(old, new)

    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    old_q = f"Q_NLOAD PN1 NLOAD_BASE NLOAD_E {npn}"
    if old_q not in prefix:
        raise SystemExit("Could not locate original Q_NLOAD")
    prefix = prefix.replace(old_q, f"Q_NLOAD NLOAD_C NLOAD_BASE NLOAD_E {npn}")

    prefix += f"""
* PNP source-current compensation, retained from the corrected C5 fixture.
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}

* Candidate C: cascode bias tracks the lower NPN collector through a
* physically modeled PNP emitter follower. No ideal bias source is used.
R_PCAS_E VP NCAS_B 47k
R_PCAS_C PCAS_C VN 47k
Q_PCAS_TRACK NCAS_B NLOAD_C PCAS_C {pnp}
Q_NCAS PN1 NCAS_B NLOAD_C {npn}

V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C5 CANDIDATE C TRACKING CASCODE ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_E) v(NLOAD_BASE) v(NLOAD_E) v(NLOAD_C) v(NCAS_B) v(PCAS_C)
print @Q_PLOAD[ic] @Q_NLOAD[ic] @Q_NCAS[ic] @Q_PLOAD_COMP1[ic] @Q_NLOAD_COMP[ic] @Q_PCAS_TRACK[ic]
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
let NLOAD_VCE = v(NLOAD_C)-v(NLOAD_E)
let NLOAD_VCB = v(NLOAD_C)-v(NLOAD_BASE)
let NCAS_VCE = v(PN1)-v(NLOAD_C)
let NCAS_VCB = v(PN1)-v(NCAS_B)
let PCAS_VEC = v(NCAS_B)-v(PCAS_C)
let PCAS_VEB = v(NCAS_B)-v(NLOAD_C)
print PLOAD_VEC NLOAD_VCE NLOAD_VCB NCAS_VCE NCAS_VCB PCAS_VEC PCAS_VEB
ac dec 100 10 100k
let ZKA_VEC = (v(PN1)-v(KA))/1m
let ZKA_MAG = mag(ZKA_VEC)
let ZKA_PHASE = ph(ZKA_VEC)
meas ac ZKA_100 FIND ZKA_MAG AT=100
meas ac ZKA_1K FIND ZKA_MAG AT=1k
meas ac ZKA_10K FIND ZKA_MAG AT=10k
meas ac ZKA_PHASE_1K FIND ZKA_PHASE AT=1k
tran 5u 20m 0 5u
wrdata artifacts/C5_CANDIDATE_C_TRACKING_TRAN.dat v(KA) v(PN1) v(NLOAD_C) v(NCAS_B)
quit
.endc
.end
"""
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "C5_C_TRACKING_CASCODE.cir").write_text(prefix)
    print("Generated C5 candidate-C tracking-cascode deck")


if __name__ == "__main__":
    main()
