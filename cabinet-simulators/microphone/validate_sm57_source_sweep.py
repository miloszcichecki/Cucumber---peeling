#!/usr/bin/env python3
"""Analytical regression check for SM57_SOURCE_LEVEL_SWEEP_R0.1.cir.

This validates the deck's source constants and expected Thevenin load levels.
It does not execute ngspice and does not validate the capsule or active filters.
"""
from math import isclose, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
DECK = HERE / "SM57_SOURCE_LEVEL_SWEEP_R0.1.cir"
text = DECK.read_text(encoding="utf-8")
for token in ("RSRC=310", "RLOAD=100k", "SENS=1.584893m", "P94=1", "P100=1.995262",
              "P110=6.309573", "P120=19.952623", "P130=63.095734", "P140=199.526231"):
    assert token in text, f"Deck constant missing or changed: {token}"

rs, rl, sens = 310.0, 100_000.0, 1.584893e-3
load_ratio = rl / (rl + rs)
levels = (94, 100, 110, 120, 130, 140)

print("SPL_dB,open_circuit_mVrms,loaded_mVrms,loaded_mVpeak")
for spl in levels:
    pressure_ratio = 10 ** ((spl - 94) / 20)
    open_rms = sens * pressure_ratio
    loaded_rms = open_rms * load_ratio
    loaded_peak = loaded_rms * sqrt(2)
    print(f"{spl},{open_rms*1e3:.6f},{loaded_rms*1e3:.6f},{loaded_peak*1e3:.6f}")

assert isclose(load_ratio, 0.99690958, rel_tol=0, abs_tol=1e-8)
assert isclose(sens * 10 ** ((140 - 94) / 20) * load_ratio, 0.31525045, rel_tol=2e-6)
assert isclose(10_000 / (10_000 + rs), 0.96993210, rel_tol=0, abs_tol=1e-8)
print("PASS: analytical source/load regression checks")
