#!/usr/bin/env python3
"""Analyze V2B cascade C3 AC, impedance and transient data."""
from pathlib import Path
import json
import re
import sys
import numpy as np

ART = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts")

def meas(log, key):
    txt = Path(log).read_text(errors="replace")
    m = re.search(rf"(?im)^\s*{re.escape(key)}\s*=\s*([-+0-9.eE]+)", txt)
    return float(m.group(1)) if m else None

def deg(x):
    return float(np.degrees(x)) if x is not None else None

def harmonic_fit(t, y, f0=1000.0, nh=10):
    cols = [np.ones_like(t)]
    for h in range(1, nh + 1):
        cols.extend((np.sin(2*np.pi*h*f0*t), np.cos(2*np.pi*h*f0*t)))
    c, *_ = np.linalg.lstsq(np.column_stack(cols), y, rcond=None)
    amps = [float(np.hypot(c[2*h-1], c[2*h])) for h in range(1, nh+1)]
    return amps[0], 100.0*np.sqrt(np.sum(np.square(amps[1:])))/amps[0]

def waveform(path):
    path = Path(path)
    names = [x.lower() for x in path.read_text(errors="replace").splitlines()[0].split()]
    arr = np.loadtxt(path, skiprows=1)
    if arr.ndim != 2 or arr.shape[1] != len(names):
        raise SystemExit(f"Unexpected waveform shape/header in {path}: {arr.shape} / {names}")
    ix = {n: names.index(n) for n in ("time", "v(vin_src)", "v(pv2)", "v(vib_dry)", "v(ka)")}
    t = arr[:, ix["time"]]
    vin = arr[:, ix["v(vin_src)"]]
    vout = arr[:, ix["v(pv2)"]]
    vib = arr[:, ix["v(vib_dry)"]]
    ka = arr[:, ix["v(ka)"]]
    mask = (t >= 0.05) & (t < 0.1)
    if int(mask.sum()) < 10000:
        raise SystemExit(f"Insufficient settled waveform samples in {path}: {int(mask.sum())}")
    ai, _ = harmonic_fit(t[mask], vin[mask])
    ao, thd = harmonic_fit(t[mask], vout[mask])
    adry, dry_thd = harmonic_fit(t[mask], vib[mask])
    return {
        "samples": int(mask.sum()),
        "input_fundamental_vpk": ai,
        "pv2_fundamental_vpk": ao,
        "loaded_gain_vv": ao/ai,
        "pv2_thd_percent_h2_h10": thd,
        "vib_dry_fundamental_vpk": adry,
        "vib_dry_thd_percent_h2_h10": dry_thd,
        "ka_mean_v": float(np.mean(ka[mask])),
        "ka_pp_v": float(np.max(ka[mask])-np.min(ka[mask])),
    }

def printed(log, key):
    for line in Path(log).read_text(errors="replace").splitlines():
        if "=" not in line:
            continue
        left, right = line.split("=", 1)
        if left.strip().lower() == key.lower():
            m = re.search(r"[-+0-9.eE]+", right)
            return float(m.group(0)) if m else None
    return None

def main():
    log = ART / "V2B_C3_100mV.log"
    zout = ART / "V2B_C3_ZOUT.log"
    zout_1k = meas(zout, "zout_1k")
    if zout_1k is None or not np.isfinite(zout_1k) or zout_1k < 1000.0:
        raise SystemExit(f"Invalid output-impedance extraction: Zout(1 kHz)={zout_1k!r}; do not accept zero/near-zero results")
    ka_log = ART / "V2B_C3_100mV.log"
    ka_v = printed(ka_log, "v(ka)")
    pn1_v = printed(ka_log, "v(pn1)")
    nload_e_v = printed(ka_log, "v(nload_e)")
    v2b1_e_v = printed(ka_log, "v(v2b1_e)")
    v2b1_c_v = printed(ka_log, "v(v2b1_c)")
    v2b2_e_v = printed(ka_log, "v(v2b2_e)")
    v2b2_c_v = printed(ka_log, "v(v2b2_c)")
    v2b3_e_v = printed(ka_log, "v(v2b3_e)")
    pv2_v = printed(ka_log, "v(pv2)")
    nload_ic = printed(ka_log, "@q_nload[ic]")
    v2b1_ic = printed(ka_log, "@q_v2b1[ic]")
    if None in (ka_v, pn1_v, nload_e_v, v2b1_e_v, v2b1_c_v, v2b2_e_v, v2b2_c_v, v2b3_e_v, pv2_v, nload_ic, v2b1_ic):
        raise SystemExit("Missing DC operating-point print values in C3 ngspice log")
    nload_vce = pn1_v - nload_e_v
    stage_vce = {
        "V2B1": v2b1_c_v-v2b1_e_v,
        "V2B2": v2b2_c_v-v2b2_e_v,
        "V2B3": pv2_v-v2b3_e_v,
        "NLOAD": nload_vce,
    }
    if min(stage_vce.values()) < 0.25:
        raise SystemExit(f"Transistor at or near saturation: VCE values {stage_vce}")
    zka_log = ART / "V2B_C3_KA_Z.log"
    zka_1k = meas(zka_log, "zka_1k")
    if zka_1k is None or not np.isfinite(zka_1k) or zka_1k < 1000.0:
        raise SystemExit(f"Invalid KA load-cell impedance extraction: ZKA(1 kHz)={zka_1k!r}")
    result = {
        "candidate": "V2B cascade C3 — Central 2N5088 three-stage CE + 2N5088 Darlington input buffer + physical 2N5087/2N5088 KA load cell",
        "scope": "Initial local candidate screening fixture; common +/-15 V; factory 20 nF C_VIB_DRY and original VIB_DRY dry/reverb input branches retained; full connected V2A/TMB and complete downstream replacement integration still open.",
        "reference_targets": {
            "loaded_gain_1k_vv": 271.9,
            "zout_1k_ohm": 36622.0,
            "zin_1k_ohm": 824629.0,
            "zin_phase_1k_deg": -32.94,
            "input_levels_vpk": [0.0038882, 0.0096977],
            "pv2_targets_vpk": [1.05772, 2.63916],
        },
        "dc_operating_point": {
            "ka_v": ka_v,
            "nload_current_ma": nload_ic*1000.0,
            "v2b1_current_ma": v2b1_ic*1000.0,
            "nload_vce_v": nload_vce,
            "stage_vce_v": stage_vce,
            "ka_target_v": 2.1726,
            "normal_load_current_target_ma": 1.32478,
            "v2b1_current_target_ma": 1.32478
        },
        "ka_load_impedance": {
            "zka_100_ohm": meas(zka_log, "zka_100"),
            "zka_1k_ohm": zka_1k,
            "zka_1k_phase_deg": deg(meas(zka_log, "zka_1k_phase")),
            "zka_10k_ohm": meas(zka_log, "zka_10k")
        },
        "ac": {
            "gain_100_vv": meas(log, "gain_100"),
            "gain_1k_vv": meas(log, "gain_1k"),
            "gain_1k_db": meas(log, "gain_1k_db"),
            "gain_1k_phase_deg": deg(meas(log, "gain_1k_phase")),
            "gain_10k_vv": meas(log, "gain_10k"),
            "zin_100_ohm": meas(log, "zin_100"),
            "zin_1k_ohm": meas(log, "zin_1k"),
            "zin_1k_phase_deg": deg(meas(log, "zin_1k_phase")),
            "zin_10k_ohm": meas(log, "zin_10k"),
            "zout_100_ohm": meas(zout, "zout_100"),
            "zout_1k_ohm": meas(zout, "zout_1k"),
            "zout_1k_phase_deg": deg(meas(zout, "zout_1k_phase")),
            "zout_100_phase_deg": deg(meas(zout, "zout_100_phase")),
            "zout_10k_phase_deg": deg(meas(zout, "zout_10k_phase")),
            "zout_10k_ohm": meas(zout, "zout_10k"),
        },
        "transient_100mV_guitar_equivalent": waveform(ART / "V2B_C3_100mV.dat"),
        "transient_250mV_guitar_equivalent": waveform(ART / "V2B_C3_250mV.dat"),
    }
    (ART / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
