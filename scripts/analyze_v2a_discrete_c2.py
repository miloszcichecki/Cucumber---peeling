#!/usr/bin/env python3
"""Analyze the C1 physical V2A candidate transient outputs."""
from pathlib import Path
import json
import re
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ART = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts"
OUT = ART / "summary.json"

def parse_meas(log: Path, key: str):
    text = log.read_text(errors="replace")
    m = re.search(rf"(?im)^\s*{re.escape(key)}\s*=\s*([-+0-9.eE]+)", text)
    return float(m.group(1)) if m else None

def harmonic_fit(t, y, f0=1000.0, nh=10):
    t = np.asarray(t, dtype=float)
    y = np.asarray(y, dtype=float)
    cols = [np.ones_like(t)]
    for h in range(1, nh + 1):
        cols.append(np.sin(2 * np.pi * h * f0 * t))
        cols.append(np.cos(2 * np.pi * h * f0 * t))
    mat = np.column_stack(cols)
    coef, *_ = np.linalg.lstsq(mat, y, rcond=None)
    amps = [float(np.hypot(coef[2*h-1], coef[2*h])) for h in range(1, nh + 1)]
    thd = 100.0 * float(np.sqrt(np.sum(np.square(amps[1:])))) / amps[0]
    return amps[0], thd

def load_wave(path: Path):
    header = path.read_text(errors="replace").splitlines()[0].split()
    names = [name.strip().lower() for name in header]
    arr = np.loadtxt(path, skiprows=1)
    if arr.ndim != 2 or arr.shape[1] != len(names):
        raise SystemExit(f"Unexpected wrdata shape/header in {path}: {arr.shape} / {names}")
    try:
        ti = names.index("time")
        vi = names.index("v(v2a_grid)")
        vo = names.index("v(q1_c)")
    except ValueError as exc:
        raise SystemExit(f"Required transient vectors missing in {path}: {names}") from exc
    t = arr[:, ti]
    vin = arr[:, vi]
    vout = arr[:, vo]
    mask = (t >= 0.05) & (t < 0.1)
    if int(mask.sum()) < 10000:
        raise SystemExit(f"{path}: expected >=10000 samples in 50-100 ms, got {int(mask.sum())}")
    ain, _ = harmonic_fit(t[mask], vin[mask])
    aout, thd = harmonic_fit(t[mask], vout[mask])
    return {
        "samples": int(mask.sum()),
        "input_fundamental_vpk": ain,
        "collector_fundamental_vpk": aout,
        "loaded_gain_vv": aout / ain,
        "collector_thd_percent_h2_h10": thd,
    }

def main():
    a100 = load_wave(ART / "C2_100mV.dat")
    a250 = load_wave(ART / "C2_250mV.dat")
    log100 = ART / "C2_100mV.log"
    logz = ART / "C2_ZOUT.log"
    result = {
        "candidate": "C2 — TI OPA1655ID + Central 2N5088",
        "scope": "Physical candidate components only; original TMB/Volume pot models and 47 nF coupling retained",
        "ac": {
            "gain_1k_vv": parse_meas(log100, "gain_1k"),
            "gain_1k_db": parse_meas(log100, "gain_db_1k"),
            "gain_phase_1k_deg": (parse_meas(log100, "gain_phase_1k") * 180.0 / np.pi) if parse_meas(log100, "gain_phase_1k") is not None else None,
            "zin_1k_ohm": parse_meas(log100, "zin_mag_1k"),
            "zin_phase_1k_deg": (parse_meas(log100, "zin_phase_1k") * 180.0 / np.pi) if parse_meas(log100, "zin_phase_1k") is not None else None,
            "zout_1k_ohm": parse_meas(logz, "zout_mag_1k"),
            "zout_phase_1k_deg": (parse_meas(logz, "zout_phase_1k") * 180.0 / np.pi) if parse_meas(logz, "zout_phase_1k") is not None else None,
        },
        "transient_100mV": a100,
        "transient_250mV": a250,
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
