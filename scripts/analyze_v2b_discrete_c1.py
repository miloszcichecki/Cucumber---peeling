#!/usr/bin/env python3
"""Analyze physical V2B hybrid candidate transient outputs and AC measurements."""
from pathlib import Path
import json
import re
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ART = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts"
OUT = ART / "summary.json"

def meas(log: Path, key: str):
    txt = log.read_text(errors="replace")
    m = re.search(rf"(?im)^\s*{re.escape(key)}\s*=\s*([-+0-9.eE]+)", txt)
    return float(m.group(1)) if m else None

def deg(x):
    return x * 180.0 / np.pi if x is not None else None

def fit(t, y, f0=1000.0, nh=10):
    t = np.asarray(t, dtype=float)
    y = np.asarray(y, dtype=float)
    cols = [np.ones_like(t)]
    for h in range(1, nh + 1):
        cols.extend((np.sin(2*np.pi*h*f0*t), np.cos(2*np.pi*h*f0*t)))
    c, *_ = np.linalg.lstsq(np.column_stack(cols), y, rcond=None)
    amps = [float(np.hypot(c[2*h-1], c[2*h])) for h in range(1, nh+1)]
    return amps[0], 100.0 * float(np.sqrt(np.sum(np.square(amps[1:])))) / amps[0]

def waveform(path: Path):
    header = [x.lower() for x in path.read_text(errors="replace").splitlines()[0].split()]
    arr = np.loadtxt(path, skiprows=1)
    if arr.ndim != 2 or arr.shape[1] != len(header):
        raise SystemExit(f"Unexpected wrdata shape/header in {path}: {arr.shape} / {header}")
    ix = {name: header.index(name) for name in ("time", "v(v2b_in)", "v(v2b_out)", "v(pi_in)")}
    t = arr[:, ix["time"]]
    vin = arr[:, ix["v(v2b_in)"]]
    vout = arr[:, ix["v(v2b_out)"]]
    pi = arr[:, ix["v(pi_in)"]]
    mask = (t >= 0.05) & (t < 0.1)
    if int(mask.sum()) < 10000:
        raise SystemExit(f"{path}: insufficient 50–100 ms samples: {int(mask.sum())}")
    ai, _ = fit(t[mask], vin[mask])
    ao, thd = fit(t[mask], vout[mask])
    api, pi_thd = fit(t[mask], pi[mask])
    return {
        "samples": int(mask.sum()),
        "input_fundamental_vpk": ai,
        "v2b_output_fundamental_vpk": ao,
        "v2b_output_gain_vv": ao / ai,
        "v2b_output_thd_percent_h2_h10": thd,
        "pi_input_fundamental_vpk": api,
        "pi_input_thd_percent_h2_h10": pi_thd,
    }

def main():
    log = ART / "V2B_100mV.log"
    zout = ART / "V2B_ZOUT.log"
    result = {
        "candidate": "V2B C1 — OPA1655 input buffer + Central 2N5088 gain cell + OPA1655 gain stage",
        "scope": "Physical components only; V2B input load and factory 100 nF / 220 kΩ PI interface included",
        "ac": {
            "gain_100_vv": meas(log, "gain_100"),
            "gain_100_phase_deg": deg(meas(log, "gain_100_phase")),
            "gain_1k_vv": meas(log, "gain_1k"),
            "gain_1k_db": meas(log, "gain_1k_db"),
            "gain_1k_phase_deg": deg(meas(log, "gain_1k_phase")),
            "gain_10k_vv": meas(log, "gain_10k"),
            "gain_10k_phase_deg": deg(meas(log, "gain_10k_phase")),
            "zin_1k_ohm": meas(log, "zin_1k"),
            "zin_1k_phase_deg": deg(meas(log, "zin_1k_phase")),
            "zout_100_ohm": meas(zout, "zout_100"),
            "zout_100_phase_deg": deg(meas(zout, "zout_100_phase")),
            "zout_1k_ohm": meas(zout, "zout_1k"),
            "zout_1k_phase_deg": deg(meas(zout, "zout_1k_phase")),
            "zout_10k_ohm": meas(zout, "zout_10k"),
            "zout_10k_phase_deg": deg(meas(zout, "zout_10k_phase")),
        },
        "transient_100mV_guitar_equivalent": waveform(ART / "V2B_100mV.dat"),
        "transient_250mV_guitar_equivalent": waveform(ART / "V2B_250mV.dat"),
        "tube_reference_output_targets_vpk": {"100mV_input": 1.05772, "250mV_input": 2.63916},
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
