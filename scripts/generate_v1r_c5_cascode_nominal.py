#!/usr/bin/env python3
"""Generate a small nominal trim sweep for a cascode-isolated V1R load port."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
OUT = ROOT / "build" / "v1r_cascode_nominal"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"
R_PLOAD_E_VALUES = (2860.0, 2865.0, 2870.0, 2875.0, 2880.0)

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
    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    # Match the C4 selected-nominal test fixture exactly before adding the cascode.
    replacements = {
        "R_NLOAD_BTOP VP NLOAD_B 230k": "R_NLOAD_BTOP VP NLOAD_B 340k",
        "R_NLOAD_BBOT NLOAD_B 0 100k": "R_NLOAD_BBOT NLOAD_B NLOAD_BCOMP 100k",
        "R_NLOAD_E NLOAD_E KA 1k": "R_NLOAD_E NLOAD_E KA 620",
        "R_PLOAD_BTOP VP PLOAD_B 68k": "R_PLOAD_BTOP PLOAD_FEED PLOAD_B 40.5k",
        "R_PN1_PULLUP VP PN1 1meg": "R_PN1_PULLUP VP PN1 1.3meg",
        "R_RP RP_MID KA 61.7k": "R_RP RP_MID KA 65.1k",
    }
    for old_line, new_line in replacements.items():
        if old_line not in prefix:
            raise SystemExit(f"Missing expected C3 fixture line: {old_line}")
        prefix = prefix.replace(old_line, new_line)
    prefix = prefix.replace("__NPN_MODEL__", npn).replace("__PNP_MODEL__", pnp)
    # Isolate the original NPN sink collector from PN1 and insert a common-base cascode.
    prefix = prefix.replace(
        "Q_NLOAD PN1 NLOAD_BASE NLOAD_E " + npn,
        "Q_NLOAD NLOAD_C NLOAD_BASE NLOAD_E " + npn
    )
    if "Q_NLOAD NLOAD_C" not in prefix:
        raise SystemExit("Could not locate original Q_NLOAD line; refusing to emit a changed deck")
    prefix += f"""
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
Q_NLOAD_COMP NLOAD_BCOMP NLOAD_BCOMP 0 {npn}
"""
    OUT.mkdir(parents=True, exist_ok=True)
    for rpe in R_PLOAD_E_VALUES:
                              f"R_PLOAD_E VP PLOAD_E {rpe:.1f}")
        deck = deck.replace("R_PLOAD_E VP PLOAD_E 3.95k", f"R_PLOAD_E VP PLOAD_E {rpe:.1f}")
        deck += f"""
* V1R C5 diagnostic: common-base cascode isolates Q_NLOAD from PN1.
* The divider sets Q_NCAS base near 4.8 V; the emitter sits near 4.1 V.
R_NCAS_BTOP VP NCAS_B 100k
R_NCAS_BBOT NCAS_B 0 49.9k
Q_NCAS PN1 NCAS_B NLOAD_C {npn}

* DC test fixture: same KA bias and 1 kHz port-impedance reference as C4.
V_KA_BIAS KA 0 DC 2.1726 AC 0
I_KA_TEST KA PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === V1R C5 CASCODE R_PLOAD_E={rpe:.1f} OHM ===
print v(KA) v(PN1) v(PLOAD_B) v(PLOAD_E) v(NLOAD_BASE) v(NLOAD_E) v(NLOAD_C) v(NCAS_B)
print @Q_NLOAD[ic] @Q_PLOAD[ic] @Q_NCAS[ic] @Q_NLOAD_COMP[ic] @Q_PLOAD_COMP1[ic]
let NLOAD_VCE = v(NLOAD_C)-v(NLOAD_E)
let NCAS_VCE = v(PN1)-v(NLOAD_C)
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
print NLOAD_VCE NCAS_VCE PLOAD_VEC
ac dec 100 10 100k
let ZKA_VEC = (v(PN1)-v(KA))/1m
let ZKA_MAG = mag(ZKA_VEC)
let ZKA_PHASE = ph(ZKA_VEC)
meas ac ZKA_100 FIND ZKA_MAG AT=100
meas ac ZKA_1K FIND ZKA_MAG AT=1k
meas ac ZKA_10K FIND ZKA_MAG AT=10k
quit
.endc
.end
"""
        name = f"V1R_C5_RPE_{int(rpe)}"
        (OUT / f"{name}.cir").write_text(deck)
    print(f"Generated {len(R_PLOAD_E_VALUES)} nominal cascode trim decks")

if __name__ == "__main__":
    main()