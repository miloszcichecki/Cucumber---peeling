#!/usr/bin/env python3
"""Generate physical-part V2B hybrid candidate decks from official vendor models."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT_DIR = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v2b_c1"
BASE = ROOT / "tests" / "AB763_V2B_DISCRETE_C1_HYBRID_OPA1655_2N5088.cir"

def first_npn_model(path: Path) -> str:
    for line in path.read_text(errors="replace").splitlines():
        m = re.match(r"\s*\.model\s+(\S+)\s+npn\b", line, re.I)
        if m:
            return m.group(1)
    raise SystemExit(f"No NPN .MODEL found in official Central model: {path}")

def opa_subckt(path: Path) -> str:
    for line in path.read_text(errors="replace").splitlines():
        m = re.match(r"\s*\.subckt\s+(OPA1655)\b", line, re.I)
        if m:
            return m.group(1)
    raise SystemExit(f"Official TI OPA1655 subcircuit not found in {path}")

def main():
    qfile = MODEL_DIR / "2N5088.LIB"
    ofile = MODEL_DIR / "OPA1655.LIB"
    if not qfile.exists() or not ofile.exists():
        raise SystemExit("Missing official Central 2N5088 or TI OPA1655 model file")
    base = BASE.read_text()
    base = base.replace("2N5088", first_npn_model(qfile))
    base = base.replace("OPA1655", opa_subckt(ofile))
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    (OUT_DIR / "V2B_100mV.cir").write_text(base)

    deck250 = base.replace(".param VIN_PK=3.8882m", ".param VIN_PK=9.6977m")
    deck250 = re.sub(r"(?m)^ac dec 100 10 100k\s*\n", "", deck250)
    deck250 = re.sub(r"(?m)^let (gain_vec|gain_mag|gain_db|gain_phase|zin_vec|zin_mag|zin_phase) .*\n", "", deck250)
    deck250 = re.sub(r"(?m)^meas ac .*\n", "", deck250)
    deck250 = deck250.replace("artifacts/V2B_100mV.dat", "artifacts/V2B_250mV.dat")
    (OUT_DIR / "V2B_250mV.cir").write_text(deck250)

    zout = base.replace("V_IN V2B_IN 0 DC 0 AC 1 SIN(0 {VIN_PK} 1k)",
                        "V_IN V2B_IN 0 DC 0 AC 0")
    zout = zout.replace("C_OUT V2B_OUT PI_IN 100n", "I_OUT_TEST V2B_OUT 0 DC 0 AC 1")
    zout = zout.replace("R_PI_GRID PI_IN 0 220k", "")
    cstart = zout.index(".control")
    cend = zout.index(".endc", cstart) + len(".endc")
    control = """.control
set noaskquit
op
ac dec 100 10 100k
let zout_vec = -v(V2B_OUT)
let zout_mag = mag(zout_vec)
let zout_phase = ph(zout_vec)
meas ac ZOUT_100 FIND zout_mag AT=100
meas ac ZOUT_100_PHASE FIND zout_phase AT=100
meas ac ZOUT_1K FIND zout_mag AT=1k
meas ac ZOUT_1K_PHASE FIND zout_phase AT=1k
meas ac ZOUT_10K FIND zout_mag AT=10k
meas ac ZOUT_10K_PHASE FIND zout_phase AT=10k
quit
.endc"""
    zout = zout[:cstart] + control + zout[cend:]
    (OUT_DIR / "V2B_ZOUT.cir").write_text(zout)

    print(f"Central NPN model: {first_npn_model(qfile)}")
    print(f"TI op-amp subcircuit: {opa_subckt(ofile)}")
    for name in ("V2B_100mV.cir", "V2B_250mV.cir", "V2B_ZOUT.cir"):
        print(f"Generated {OUT_DIR / name}")

if __name__ == "__main__":
    main()
