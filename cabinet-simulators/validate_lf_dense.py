#!/usr/bin/env python3
"""Dense ideal-op-amp LF validation for CAB FENDER Twin and Bassman.

Standard-library only. Compares the actual R0.4 component-network equations
with the independently parameterized acoustic reference curves over 2,001
logarithmic points from 20 Hz to 1 kHz. This is not a finite-GBW or hardware
simulation.
"""
from __future__ import annotations

import cmath
import math

POINTS = 2001
F_MIN_HZ = 20.0
F_MAX_HZ = 1000.0
F_REF_HZ = 1000.0


def twin_target(f: float) -> complex:
    s = 1j * 2.0 * math.pi * f
    w1 = 2.0 * math.pi * 109.18
    w0 = 2.0 * math.pi * 113.0
    q = 1.02
    return (s / (s + w1)) * (s * s / (s * s + (w0 / q) * s + w0 * w0))


def bassman_coefficients() -> tuple[float, float, float, float]:
    fs, qts, ql, fb = 97.0, 1.62, 7.0, 80.0
    vas_each_l, vb_net_l, driver_count = 27.4, 75.4, 4
    h = fb / fs
    alpha = driver_count * vas_each_l / vb_net_l
    a1 = 1.0 / (ql * math.sqrt(h)) + math.sqrt(h) / qts
    a2 = (alpha + 1.0) / h + h + 1.0 / (ql * qts)
    a3 = 1.0 / (qts * math.sqrt(h)) + math.sqrt(h) / ql
    f0 = fs * math.sqrt(h)
    return a1, a2, a3, f0


def bassman_target(f: float) -> complex:
    a1, a2, a3, f0 = bassman_coefficients()
    x = 1j * f / f0
    return x**4 / (x**4 + a3 * x**3 + a2 * x**2 + a1 * x + 1.0)


def mfb_highpass(f: float, c: float, r1: float, r2: float) -> complex:
    s = 1j * 2.0 * math.pi * f
    # Inverting MFB HP: C1=C2=C3=C, R1 to ground, R2 feedback.
    return -(r2 * s * s * c * c) / (1.0 / r1 + 3.0 * s * c + r2 * s * s * c * c)


def twin_r04(f: float) -> complex:
    s = 1j * 2.0 * math.pi * f
    r1, c1 = 31.0e3, 47.0e-9
    r2, c2 = 63.4e3, 22.0e-9
    k = 1.0 + 102.0e3 / 100.0e3
    w0 = 1.0 / (r2 * c2)
    q = 1.0 / (3.0 - k)
    hp1 = s / (s + 1.0 / (r1 * c1))
    hp2 = k * (s / w0) ** 2 / ((s / w0) ** 2 + (s / w0) / q + 1.0)
    rsh = 1.0 / (1.0 / 10.0e3 + 1.0 / 100.0e3)
    divider = rsh / (9.09e3 + rsh)
    return hp1 * hp2 * divider


def bassman_r04(f: float) -> complex:
    return mfb_highpass(f, 56.0e-9, 5.70e3, 640.0e3) * mfb_highpass(
        f, 33.0e-9, 3.43e3, 249.0e3
    )


def relative_db(h: complex, href: complex) -> float:
    return 20.0 * math.log10(abs(h) / abs(href))


def evaluate(label: str, circuit, target, limit_db: float) -> tuple[float, float]:
    href_c = circuit(F_REF_HZ)
    href_t = target(F_REF_HZ)
    max_error, max_frequency = -1.0, F_MIN_HZ
    for i in range(POINTS):
        f = F_MIN_HZ * (F_MAX_HZ / F_MIN_HZ) ** (i / (POINTS - 1))
        actual = relative_db(circuit(f), href_c)
        expected = relative_db(target(f), href_t)
        error = actual - expected
        if abs(error) > max_error:
            max_error, max_frequency = abs(error), f
    print(f"{label}: max_abs_error={max_error:.4f} dB at {max_frequency:.2f} Hz")
    if not math.isfinite(max_error) or max_error > limit_db:
        raise SystemExit(f"FAIL: {label} exceeds {limit_db:.3f} dB")
    return max_error, max_frequency


def main() -> None:
    a1, a2, a3, f0 = bassman_coefficients()
    print(
        f"Bassman Small model: a1={a1:.9f}, a2={a2:.9f}, "
        f"a3={a3:.9f}, f0={f0:.6f} Hz"
    )
    evaluate("Twin R0.4", twin_r04, twin_target, 0.20)
    evaluate("Bassman R0.4", bassman_r04, bassman_target, 0.10)
    print(f"PASS: {POINTS}-point ideal-network comparison, {F_MIN_HZ:g} Hz–{F_MAX_HZ:g} Hz.")


if __name__ == "__main__":
    main()
