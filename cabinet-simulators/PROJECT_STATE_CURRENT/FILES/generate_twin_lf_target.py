#!/usr/bin/env python3
"""Generate the authoritative Twin LF target from the stated analogue model.

No third-party packages required. Output is normalized to the exact 1 kHz
magnitude, so absolute output trim is deliberately excluded.
"""
from __future__ import annotations

import cmath
import math

FC_DIPOLE_HZ = 109.18
FC_DRIVER_HZ = 113.0
Q_DRIVER = 1.02
F_REF_HZ = 1000.0
FREQUENCIES_HZ = (
    20, 26, 40, 50, 70, 80, 100, 113, 150, 169, 200, 250,
    500, 1000, 1500, 2000, 3000, 4000, 6000, 8000, 10000, 20000,
)


def response(f_hz: float) -> complex:
    s = 1j * 2.0 * math.pi * f_hz
    w1 = 2.0 * math.pi * FC_DIPOLE_HZ
    w0 = 2.0 * math.pi * FC_DRIVER_HZ
    h_dipole = s / (s + w1)
    h_driver = s * s / (s * s + (w0 / Q_DRIVER) * s + w0 * w0)
    return h_dipole * h_driver


def db_relative_to_reference(f_hz: float) -> float:
    h = response(f_hz)
    href = response(F_REF_HZ)
    return 20.0 * math.log10(abs(h) / abs(href))


def main() -> None:
    print("frequency_hz,target_db_rel_1khz")
    for f_hz in FREQUENCIES_HZ:
        print(f"{f_hz},{db_relative_to_reference(f_hz):.6f}")


if __name__ == "__main__":
    main()
