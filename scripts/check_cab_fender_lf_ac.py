#!/usr/bin/env python3
"""Numerical regression checks for the CAB-FENDER ideal LF AC testbench."""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

ROW = re.compile(
    r"^\s*(\d+)\s+([0-9.eE+-]+)\s+([0-9.eE+-]+)\s+([0-9.eE+-]+)\s*$"
)


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def nearest(rows, frequency: float):
    return min(rows, key=lambda row: abs(row[1] - frequency))


def main() -> None:
    if len(sys.argv) != 2:
        fail("usage: check_cab_fender_lf_ac.py NGSPICE_LOG")
    path = Path(sys.argv[1])
    if not path.is_file():
        fail(f"log not found: {path}")

    rows = []
    for line in path.read_text(errors="replace").splitlines():
        match = ROW.match(line)
        if match:
            index, frequency, f1_db, f2_db = match.groups()
            rows.append((int(index), float(frequency), float(f1_db), float(f2_db)))

    if len(rows) != 401:
        fail(f"expected 401 AC rows, found {len(rows)}")
    if not math.isclose(rows[0][1], 10.0, rel_tol=1e-6):
        fail(f"unexpected start frequency: {rows[0][1]}")
    if not math.isclose(rows[-1][1], 100_000.0, rel_tol=1e-6):
        fail(f"unexpected stop frequency: {rows[-1][1]}")

    checks = [
        (100.0, 4.820068, 11.85880, "100 Hz"),
        (1_000.0, 6.165461, 7.616744, "1 kHz"),
        (10_000.0, 6.108826, 7.552196, "10 kHz"),
    ]
    for frequency, expected_f1, expected_f2, label in checks:
        row = nearest(rows, frequency)
        if abs(row[2] - expected_f1) > 0.08:
            fail(f"CAB-F1 {label}: {row[2]:.5f} dB, expected {expected_f1:.5f} ±0.08 dB")
        if abs(row[3] - expected_f2) > 0.08:
            fail(f"CAB-F2 {label}: {row[3]:.5f} dB, expected {expected_f2:.5f} ±0.08 dB")

    peak_f1 = max(rows, key=lambda row: row[2])
    peak_f2 = max(rows, key=lambda row: row[3])
    peak_checks = [
        (peak_f1, 158.4893, 7.432743, "CAB-F1"),
        (peak_f2, 107.1519, 12.05718, "CAB-F2"),
    ]
    for row, expected_frequency, expected_db, label in peak_checks:
        if abs(row[2 if label == "CAB-F1" else 3] - expected_db) > 0.10:
            fail(f"{label} peak level outside ±0.10 dB: {row}")
        if abs(row[1] - expected_frequency) / expected_frequency > 0.02:
            fail(f"{label} peak frequency outside ±2%: {row}")

    print("PASS: ngspice AC data shape matches the R0.1 reference")
    print(f"Rows: {len(rows)} from {rows[0][1]:.3f} Hz to {rows[-1][1]:.3f} Hz")
    print(f"CAB-F1: peak {peak_f1[2]:.4f} dB at {peak_f1[1]:.3f} Hz; 1 kHz {nearest(rows, 1000)[2]:.4f} dB")
    print(f"CAB-F2: peak {peak_f2[3]:.4f} dB at {peak_f2[1]:.3f} Hz; 1 kHz {nearest(rows, 1000)[3]:.4f} dB")
    print("Scope: ideal-op-amp driver LF block only; not cabinet-target or hardware validation.")


if __name__ == "__main__":
    main()
