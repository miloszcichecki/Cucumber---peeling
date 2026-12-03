#!/usr/bin/env python3
"""Generate physical-part C1 V2A candidate decks from official vendor models."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models"
OUT_DIR = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "v2a_c1"
BASE = ROOT / "tests" / "AB763_V2A_DISCRETE_C1_2N5088_OPA1655.cir"

def first_npn_model(path: Path) -> str:
    text = path.read_text(errors="replace")
    for line in text.splitlines():
        m = re.match(r"\s*\.model\s+(\S+)\s+npn\b", line, re.I)
        if m:
            return m.group(1)
    raise SystemExit(f"No NPN .MODEL found in official Central model: {path}")

def opa_subckt(path: Path) -> str:
    text = path.read_text(errors="replace")
    for line in text.splitlines():
        m = re.match(r"\s*\.subckt\s+(OPA1655)\b", line, re.I)
        if m:
            return m.group(1)
    raise SystemExit(f"Official TI OPA1655 subcircuit not found in {path}")

def main() -> None:
    base = BASE.read_text()
    q_model_file = MODEL_DIR / "2N5088.LIB"
    opa_model_file = MODEL_DIR / "OPA1655.LIB"
    if not q_model_file.exists() or not opa_model_file.exists():
        raise SystemExit("Missing official Central 2N5088 or TI OPA1655 model file")
    q_name = first_npn_model(q_model_file)
    opa_name = opa_subckt(opa_model_file)
    base = base.replace("__Q1_MODEL__", q_name).replace("__OPA_SUBCKT__", opa_name)
    if "__Q1_MODEL__" in base or "__OPA_SUBCKT__" in base:
        raise SystemExit("Unresolved model-name placeholder")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 100 mV: full DC + AC + transient reference case.
    deck100 = base.replace(".param VIN_PK=100m", ".param VIN_PK=100m")
    (OUT_DIR / "C1_100mV.cir").write_text(deck100)

    # 250 mV: retain the same physical circuit and DC point; omit duplicate AC sweep.
    deck250 = base.replace(".param VIN_PK=100m", ".param VIN_PK=250m")
    deck250 = re.sub(r"(?m)^ac dec 100 10 100k\s*\n", "", deck250)
    deck250 = re.sub(r"(?m)^meas ac .*\n", "", deck250)
    deck250 = re.sub(r"(?m)^let (gain_vec|gain_mag|gain_db|gain_phase|zin_vec|zin_mag|zin_phase) .*\n", "", deck250)
    deck250 = deck250.replace("artifacts/C1_100mV.dat", "artifacts/C1_250mV.dat")
    (OUT_DIR / "C1_250mV.cir").write_text(deck250)

    # Separate output-impedance measurement fixture: no TMB load and no added load resistor.
    # I_OUT_TEST is external AC test equipment, not a PCB component.
    zdeck = base
    zdeck = zdeck.replace("V_IN V2A_GRID 0 DC 0 AC 1 SIN(0 {VIN_PK} 1k)",
                          "V_IN V2A_GRID 0 DC 0 AC 0")
    zdeck = zdeck.replace("C_OUT Q1_C TMB_IN 47n", "I_OUT_TEST Q1_C 0 DC 0 AC 1")
    start = zdeck.index("* Original Fender Vibrato-channel passive TMB/Volume topology.")
    end = zdeck.index(".control", start)
    zdeck = zdeck[:start] + zdeck[end:]
    cstart = zdeck.index(".control")
    cend = zdeck.index(".endc", cstart) + len(".endc")
    control = """.control
set noaskquit
op
ac dec 100 10 100k
let zout_vec = -v(Q1_C)/i(I_OUT_TEST)
let zout_mag = mag(zout_vec)
let zout_phase = ph(zout_vec)
meas ac ZOUT_MAG_1K FIND zout_mag AT=1k
meas ac ZOUT_PHASE_1K FIND zout_phase AT=1k
quit
.endc"""
    zdeck = zdeck[:cstart] + control + zdeck[cend:]
    (OUT_DIR / "C1_ZOUT.cir").write_text(zdeck)

    print(f"Central NPN model: {q_name}")
    print(f"TI op-amp subcircuit: {opa_name}")
    for name in ("C1_100mV.cir", "C1_250mV.cir", "C1_ZOUT.cir"):
        print(f"Generated {OUT_DIR / name}")

if __name__ == "__main__":
    main()
