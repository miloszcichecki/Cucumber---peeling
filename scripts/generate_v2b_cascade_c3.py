#!/usr/bin/env python3
"""Generate V2B cascade C3 decks using official Central 2N5088/2N5087 models."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT_DIR = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v2b_cascade_c3"
BASE = ROOT / "tests" / "AB763_V2B_CASCADE_C3_2N5088.cir"

def model_name(path: Path, kind: str) -> str:
    text = path.read_text(errors="replace")
    pattern = rf"(?im)^\s*\.model\s+(\S+)\s+{kind}\b"
    match = re.search(pattern, text)
    if not match:
        raise SystemExit(f"No {kind.upper()} .MODEL found in {path}")
    return match.group(1)

def main():
    npn_file = MODEL_DIR / "2N5088.LIB"
    pnp_file = MODEL_DIR / "2N5087.LIB"
    if not npn_file.exists() or not pnp_file.exists():
        raise SystemExit("Missing official Central 2N5088.LIB or 2N5087.LIB")
    base = BASE.read_text()
    base = base.replace("__NPN_MODEL__", model_name(npn_file, "npn"))
    base = base.replace("__PNP_MODEL__", model_name(pnp_file, "pnp"))
    if "__NPN_MODEL__" in base or "__PNP_MODEL__" in base:
        raise SystemExit("Unresolved transistor model placeholder")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "V2B_C3_100mV.cir").write_text(base)

    deck250 = base.replace(".param VIN_PK=3.8882m", ".param VIN_PK=9.6977m")
    deck250 = re.sub(r"(?m)^ac dec 100 10 100k\s*\n", "", deck250)
    deck250 = re.sub(r"(?m)^let (gain_vec|gain_mag|gain_db|gain_phase|zin_vec|zin_mag|zin_phase) .*\n", "", deck250)
    deck250 = re.sub(r"(?m)^meas ac .*\n", "", deck250)
    deck250 = deck250.replace("artifacts/V2B_C3_100mV.dat", "artifacts/V2B_C3_250mV.dat")
    (OUT_DIR / "V2B_C3_250mV.cir").write_text(deck250)

    zout = base.replace("V_IN VIN_SRC 0 DC 0 AC 1 SIN(0 {VIN_PK} 1k)",
                        "V_IN VIN_SRC 0 DC 0 AC 0 SIN(0 {VIN_PK} 1k)")
    start = zout.index("* Exact factory output coupling capacitor")
    end = zout.index(".control", start)
    # Remove the downstream load block first, then place the AC test source at PV2.
    # Replacing C_VIB_DRY before slicing would accidentally delete the test source.
    zout = zout[:start] + "V_OUT_TEST PV2 0 DC 0 AC 1\n\n" + zout[end:]
    cstart = zout.index(".control")
    cend = zout.index(".endc", cstart) + len(".endc")
    control = """.control
set noaskquit
op
ac dec 100 10 100k
let zout_vec = -1/i(V_OUT_TEST)
let zout_mag = mag(zout_vec)
let zout_phase = ph(zout_vec)
meas ac ZOUT_100 FIND zout_mag AT=100
meas ac ZOUT_1K FIND zout_mag AT=1k
meas ac ZOUT_1K_PHASE FIND zout_phase AT=1k
meas ac ZOUT_100_PHASE FIND zout_phase AT=100
meas ac ZOUT_10K_PHASE FIND zout_phase AT=10k
meas ac ZOUT_10K FIND zout_mag AT=10k
print v(PV2) i(V_OUT_TEST)
quit
.endc"""
    zout = zout[:cstart] + control + zout[cend:]
    (OUT_DIR / "V2B_C3_ZOUT.cir").write_text(zout)
    ka = base
    start = ka.index("* V2B input boundary")
    end = ka.index(".control", start)
    ka = ka[:start] + "V_KA_BIAS KA 0 DC 2.1726 AC 0\nV_KA_TEST PN1 KA DC 0 AC 1\n\n" + ka[end:]
    cstart = ka.index(".control")
    cend = ka.index(".endc", cstart) + len(".endc")
    ka_control = """ .control
set noaskquit
op
print v(KA) v(PN1) v(NLOAD_BASE) v(NLOAD_E) @Q_PLOAD[ic] @Q_NLOAD[ic]
ac dec 100 10 100k
let zka_vec = -1/i(V_KA_TEST)
let zka_mag = mag(zka_vec)
let zka_phase = ph(zka_vec)
meas ac ZKA_100 FIND zka_mag AT=100
meas ac ZKA_1K FIND zka_mag AT=1k
meas ac ZKA_1K_PHASE FIND zka_phase AT=1k
meas ac ZKA_10K FIND zka_mag AT=10k
quit
.endc"""
    ka = ka[:cstart] + ka_control + ka[cend:]
    (OUT_DIR / "V2B_C3_KA_Z.cir").write_text(ka)
    print(f"2N5088 model: {model_name(npn_file, 'npn')}")
    print(f"2N5087 model: {model_name(pnp_file, 'pnp')}")
    for name in ("V2B_C3_100mV.cir", "V2B_C3_250mV.cir", "V2B_C3_ZOUT.cir", "V2B_C3_KA_Z.cir"):
        print(f"Generated {OUT_DIR / name}")

if __name__ == "__main__":
    main()
