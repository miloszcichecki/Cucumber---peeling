#!/usr/bin/env python3
"""Ideal-equation checker for CAB-FENDER parallel MFB upper-band synthesis R0.1.

Standard library only. This checks the exact ideal MFB, summing-amplifier and
Sallen-Key LP2 transfer equations for the rounded candidate values. It is not
an ngspice run, real-op-amp model, tolerance analysis or hardware validation.
"""
from __future__ import annotations

import math

POINTS = 2001
F_MIN_HZ = 20.0
F_MAX_HZ = 20_000.0
F_REF_HZ = 1_000.0
C_BP_F = 10e-9

# branch tuple:
# (name, f0_target, Q_target, PEQ_G, R1, R2, R3, R_SUM, sign)
# sign=+1: direct input to inverting MFB branch (positive correction at summer)
# sign=-1: inverted input to inverting MFB branch (negative correction at summer)
PROFILES = {
    "TWIN": {
        "branches": (
            ("T1", 2000.0, 1.5, 5.93665257, 11800.0, 23700.0, 3400.0, 24300.0, +1),
            ("T2", 3000.0, 3.0, -4.94542200, 15800.0, 31600.0, 931.0, 34000.0, -1),
            ("T3", 4000.0, 2.5, 8.23942045, 9760.0, 20000.0, 866.0, 15000.0, +1),
            ("T4", 6000.0, 3.0, 3.80941145, 7870.0, 15800.0, 464.0, 38300.0, +1),
        ),
        "lp_target": (7134.99480, 0.683152882),
        "lp_circuit": (2210.0, 10e-9, 10000.0, 5360.0),
        "r_feedback_sum": 5982.0,
        "r_dry": 10000.0,
        "accept_rms_db": 0.15,
        "accept_max_db": 0.40,
    },
    "BASSMAN": {
        "branches": (
            ("B1", 1500.0, 1.5, 5.39307883, 15800.0, 31600.0, 4530.0, 28000.0, +1),
            ("B2", 3000.0, 2.0, 7.57861827, 10700.0, 21000.0, 1500.0, 16900.0, +1),
            ("B3", 4200.0, 3.0, -6.68873243, 11300.0, 22600.0, 665.0, 23200.0, -1),
            ("B4", 5500.0, 3.0, 3.81156615, 8660.0, 17400.0, 511.0, 31600.0, +1),
        ),
        "lp_target": (6032.50383, 0.673256749),
        "lp_circuit": (2610.0, 10e-9, 10000.0, 5110.0),
        "r_feedback_sum": 5620.0,
        "r_dry": 10000.0,
        "accept_rms_db": 0.20,
        "accept_max_db": 0.65,
    },
}


def mfb_bandpass(f_hz: float, r1: float, r2: float, r3: float) -> complex:
    """Inverting TI Fig. 16-34 MFB band-pass, C1=C2=10 nF."""
    s = 1j * 2.0 * math.pi * f_hz
    c = C_BP_F
    return -(r2 * r3 * c * s) / (
        r1 + r3 + 2.0 * r1 * r3 * c * s
        + r1 * r2 * r3 * c * c * s * s
    )


def peq_section(f_hz: float, f0_hz: float, q: float, g_parameter_db: float) -> complex:
    """R0.6 PEQ convention, retaining A=10**(G/40)."""
    a = 10.0 ** (g_parameter_db / 40.0)
    s = 1j * 2.0 * math.pi * f_hz
    w0 = 2.0 * math.pi * f0_hz
    return (s * s + (a / q) * w0 * s + w0 * w0) / (
        s * s + (1.0 / q) * w0 * s + w0 * w0
    )


def target_lp(f_hz: float, fc_hz: float, q: float) -> complex:
    s = 1j * 2.0 * math.pi * f_hz
    w0 = 2.0 * math.pi * fc_hz
    return w0 * w0 / (s * s + (w0 / q) * s + w0 * w0)


def circuit_lp(f_hz: float, r: float, c: float, rg: float, rf: float) -> complex:
    """Equal-RC Sallen-Key low-pass; ideal op amp."""
    gain = 1.0 + rf / rg
    q = 1.0 / (3.0 - gain)
    w0 = 1.0 / (r * c)
    s = 1j * 2.0 * math.pi * f_hz
    return gain * w0 * w0 / (s * s + (w0 / q) * s + w0 * w0)


def target_response(f_hz: float, profile: dict) -> complex:
    h = 1.0 + 0.0j
    for branch in profile["branches"]:
        _, f0, q, g, *_ = branch
        h *= peq_section(f_hz, f0, q, g)
    fc, qlp = profile["lp_target"]
    return h * target_lp(f_hz, fc, qlp)


def circuit_response(f_hz: float, profile: dict) -> complex:
    """Dry reference plus signed parallel MFB branches, then Sallen-Key LP2."""
    rfb = profile["r_feedback_sum"]
    hsum = rfb / profile["r_dry"]
    for branch in profile["branches"]:
        _, _, _, _, r1, r2, r3, r_sum, sign = branch
        am = r2 / (2.0 * r1)
        b = -mfb_bandpass(f_hz, r1, r2, r3) / am
        hsum += sign * (rfb / r_sum) * am * b
    r, c, rg, rf = profile["lp_circuit"]
    return hsum * circuit_lp(f_hz, r, c, rg, rf)


def evaluate(name: str, profile: dict) -> tuple[float, float, float, float]:
    frequencies = [
        F_MIN_HZ * (F_MAX_HZ / F_MIN_HZ) ** (i / (POINTS - 1))
        for i in range(POINTS)
    ]
    target = [target_response(f, profile) for f in frequencies]
    actual = [circuit_response(f, profile) for f in frequencies]
    ref_index = min(range(POINTS), key=lambda i: abs(frequencies[i] - F_REF_HZ))
    target_ref = target[ref_index]
    actual_ref = actual[ref_index]
    errors = [
        20.0 * math.log10(abs((a / actual_ref) / (t / target_ref)))
        for a, t in zip(actual, target)
    ]
    max_index = max(range(POINTS), key=lambda i: abs(errors[i]))
    max_error = abs(errors[max_index])
    rms_error = math.sqrt(sum(e * e for e in errors) / POINTS)
    absolute_1k = 20.0 * math.log10(abs(actual_ref))
    print(
        f"{name}: max_abs_error={max_error:.4f} dB "
        f"at {frequencies[max_index]:.1f} Hz; "
        f"RMS={rms_error:.4f} dB; absolute_1k={absolute_1k:+.4f} dB"
    )
    if max_error > profile["accept_max_db"] or rms_error > profile["accept_rms_db"]:
        raise SystemExit(f"FAIL: {name} exceeds analytical ideal-network gate")
    return max_error, rms_error, absolute_1k, frequencies[max_index]


def main() -> None:
    print("CAB-FENDER parallel MFB R0.1 — ideal equations only")
    print(f"Points: {POINTS}, range: {F_MIN_HZ:g} Hz–{F_MAX_HZ:g} Hz")
    for name, profile in PROFILES.items():
        evaluate(name, profile)
    print("PASS: analytical ideal-network gates only; no SPICE or hardware claim.")


if __name__ == "__main__":
    main()
