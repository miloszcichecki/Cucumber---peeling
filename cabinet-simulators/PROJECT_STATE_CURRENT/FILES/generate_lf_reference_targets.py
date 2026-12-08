#!/usr/bin/env python3
"""Generate normalized LF reference curves for both CAB FENDER channels.

Standard-library only. The Bassman uses the Small fourth-order vented-box
high-pass transfer. Both responses are normalized to their own 1 kHz value.
Coefficient names follow the published denominator convention:
x^4 + a3*x^3 + a2*x^2 + a1*x + 1.
"""
from __future__ import annotations

import math

F_REF_HZ = 1000.0
FREQUENCIES_HZ = (
    20, 26, 40, 50, 70, 80, 100, 113, 150, 169, 200, 250,
    500, 1000, 1500, 2000, 3000, 4000, 6000, 8000, 10000, 20000,
)

# Twin Reverb 2x12: generic open-back dipole envelope x C12N free-air resonance.
TWIN_FC_DIPOLE_HZ = 109.18
TWIN_FC_DRIVER_HZ = 113.0
TWIN_Q_DRIVER = 1.02

# Bassman 4x10: Small vented-box model. Four drivers share the net box volume.
BASS_FS_HZ = 97.0
BASS_QTS = 1.62
BASS_QLOSS = 7.0
BASS_FB_HZ = 80.0
BASS_VAS_PER_DRIVER_L = 27.4
BASS_VB_NET_L = 75.4


def twin_response(f_hz: float) -> complex:
    s = 1j * 2.0 * math.pi * f_hz
    w1 = 2.0 * math.pi * TWIN_FC_DIPOLE_HZ
    w0 = 2.0 * math.pi * TWIN_FC_DRIVER_HZ
    return (s / (s + w1)) * (
        s * s / (s * s + (w0 / TWIN_Q_DRIVER) * s + w0 * w0)
    )


def bassman_coefficients() -> tuple[float, float, float, float]:
    h = BASS_FB_HZ / BASS_FS_HZ
    alpha = 4.0 * BASS_VAS_PER_DRIVER_L / BASS_VB_NET_L
    q = BASS_QTS
    ql = BASS_QLOSS
    a1 = 1.0 / (ql * math.sqrt(h)) + math.sqrt(h) / q
    a2 = (alpha + 1.0) / h + h + 1.0 / (ql * q)
    a3 = 1.0 / (q * math.sqrt(h)) + math.sqrt(h) / ql
    f0 = BASS_FS_HZ * math.sqrt(h)
    return a1, a2, a3, f0


def bassman_response(f_hz: float) -> complex:
    a1, a2, a3, f0 = bassman_coefficients()
    x = 1j * f_hz / f0
    return x**4 / (x**4 + a3 * x**3 + a2 * x**2 + a1 * x + 1.0)


def relative_db(response_fn, f_hz: float) -> float:
    return 20.0 * math.log10(abs(response_fn(f_hz)) / abs(response_fn(F_REF_HZ)))


def main() -> None:
    a1, a2, a3, f0 = bassman_coefficients()
    print(f"# Bassman a1={a1:.9f} a2={a2:.9f} a3={a3:.9f} f0_hz={f0:.6f}")
    print("channel,frequency_hz,target_db_rel_1khz")
    for f_hz in FREQUENCIES_HZ:
        print(f"TWIN,{f_hz},{relative_db(twin_response, f_hz):.6f}")
        print(f"BASSMAN,{f_hz},{relative_db(bassman_response, f_hz):.6f}")


if __name__ == "__main__":
    main()
