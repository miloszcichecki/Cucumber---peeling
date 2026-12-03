#!/usr/bin/env python3
"""Measure the C5 PNP high-side source output impedance in isolation."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
OUT = ROOT / "build" / "v1r_c5_pnp_rout"

# Load currents are the measured Q_NCAS collector currents from the inspected
# C5 compliance logs (not Q_PLOAD currents). This reproduces the actual DC load
# on the PNP source, including the current supplied by the PN1 pull-up resistor.
CASES = (
    ("BASELINE", 2870.0, 100000.0, 1.32505508567e-3),
    ("HEADROOM_1", 2500.0, 124000.0, 1.29995151463e-3),
    ("HEADROOM_2", 2200.0, 145000.0, 1.29228949879e-3),
)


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
    npn = model_name(MODEL_DIR / "2N5088.LIB", "npn")
    pnp = model_name(MODEL_DIR / "2N5087.LIB", "pnp")
    OUT.mkdir(parents=True, exist_ok=True)

    for label, rpe, rpb, load_current in CASES:
        deck = f"""* C5 isolated PNP source Rout test — {label}
.include models/2N5088.LIB
.include models/2N5087.LIB
.temp 27
.options reltol=1e-4 abstol=1e-12 vntol=1e-7 method=gear
VCCP VP 0 DC 15
C_VP_HF VP 0 100n
C_VP_BULK VP 0 10u

* Retain the C5 PNP bias helper and measured PNP operating-point trims.
Q_PLOAD_COMP1 VP VP PLOAD_FEED {npn}
R_PLOAD_BTOP PLOAD_FEED PLOAD_B 40.5k
R_PLOAD_BBOT PLOAD_B 0 {rpb:.1f}
R_PLOAD_E VP PLOAD_E {rpe:.1f}
Q_PLOAD PN1 PLOAD_B PLOAD_E {pnp}
R_PN1_PULLUP VP PN1 1.3meg

* Replace the complete NPN sink/cascode with a DC-equivalent load.
I_LOAD PN1 0 DC {load_current:.12g} AC 0
* Small-signal current injection measures PNP-source Rout only.
I_TEST 0 PN1 DC 0 AC 1m

.control
set noaskquit
op
echo === C5 ISOLATED PNP ROUT {label} RPE={rpe:.1f} RPB={rpb:.1f} ILOAD={load_current:.9g} ===
print v(PN1) v(PLOAD_FEED) v(PLOAD_B) v(PLOAD_E)
print @Q_PLOAD[ic] @Q_PLOAD_COMP1[ic]
let PLOAD_VEB = v(PLOAD_E)-v(PLOAD_B)
let PLOAD_VEC = v(PLOAD_E)-v(PN1)
print PLOAD_VEB PLOAD_VEC
ac dec 100 10 100k
let ZPNP = v(PN1)/1m
let ZPNP_MAG = mag(ZPNP)
let ZPNP_PHASE = ph(ZPNP)
meas ac ZPNP_100 FIND ZPNP_MAG AT=100
meas ac ZPNP_1K FIND ZPNP_MAG AT=1k
meas ac ZPNP_10K FIND ZPNP_MAG AT=10k
meas ac ZPNP_PHASE_1K FIND ZPNP_PHASE AT=1k
quit
.endc
.end
"""
        (OUT / f"C5_PNP_ROUT_{label}.cir").write_text(deck)
    print(f"Generated {len(CASES)} isolated PNP Rout decks")


if __name__ == "__main__":
    main()
