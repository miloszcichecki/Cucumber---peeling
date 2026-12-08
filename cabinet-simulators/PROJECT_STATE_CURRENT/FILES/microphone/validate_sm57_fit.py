#!/usr/bin/env python3
"""Independent regression of the SM57 approximate on-axis analog transfer fit.

Checks the complex transfer function against the project's hand-digitized Shure
typical-response points. This is a fit regression, not a microphone accuracy claim.
"""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV = HERE / "SM57_ON_AXIS_DIGITIZED_APPROX_R0.1.csv"

def response_db(f_hz):
    s = 1j * 2.0 * math.pi * f_hz
    hp = s / (s + 812.8677901)
    pk1 = ((s*s + 58988.41946*s + 1.134305883e9) /
           (s*s + 25257.03281*s + 1.134305883e9))
    pk2 = ((s*s + 28201.11909*s + 4.363574754e9) /
           (s*s + 17590.47697*s + 4.363574754e9))
    lp = 1.0 / (s / 62831.8554 + 1.0)
    return 20.0 * math.log10(abs(0.969386966 * hp * pk1 * pk2 * lp))

with CSV.open(newline="", encoding="utf-8") as f:
    points = [(float(r["frequency_hz"]), float(r["relative_db_approx"]))
              for r in csv.DictReader(f)]

in_band = [(freq, target) for freq, target in points if 40 <= freq <= 15000]
errors = [(freq, response_db(freq) - target) for freq, target in in_band]
rms = math.sqrt(sum(err*err for _, err in errors) / len(errors))
max_freq, max_err = max(errors, key=lambda item: abs(item[1]))
at_1k = response_db(1000.0)
out_of_band = next(target for freq, target in points if freq == 18000)
err_18k = response_db(18000.0) - out_of_band

print(f"in_band_points={len(in_band)}")
print(f"in_band_rms_error_db={rms:.4f}")
print(f"in_band_max_abs_error_db={abs(max_err):.4f} at {max_freq:g} Hz")
print(f"normalization_at_1k_db={at_1k:.6f}")
print(f"18k_out_of_band_error_db={err_18k:.4f}")

assert len(in_band) == 22, f"expected 22 in-band points, got {len(in_band)}"
assert rms < 0.47, f"in-band RMS fit error too high: {rms:.4f} dB"
assert abs(max_err) < 0.97, f"in-band max fit error too high: {max_err:.4f} dB"
assert abs(at_1k) < 1e-6, f"1 kHz normalization is not 0 dB: {at_1k}"
assert abs(err_18k - 2.78) < 0.03, f"18 kHz diagnostic changed: {err_18k:.4f} dB"
print("PASS: SM57 approximate on-axis transfer-fit regression")
