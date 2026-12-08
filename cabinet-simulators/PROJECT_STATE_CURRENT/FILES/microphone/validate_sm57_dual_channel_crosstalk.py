#!/usr/bin/env python3
"""Run generated SM57 shared-supply crosstalk decks and report dB isolation.

The output is diagnostic only. It is not a production acceptance test because
the TI macro-model does not represent internal quad-package crosstalk.
"""
from pathlib import Path
import math
import re
import subprocess

HERE = Path(__file__).resolve().parent
DECKS = HERE / "generated_sm57_dual_crosstalk"
FREQS = ("1K", "5360", "10513", "15000")
results = []

for deck in sorted(DECKS.glob("*.cir")):
    run = subprocess.run(["ngspice", "-b", str(deck)], cwd=HERE,
                         text=True, capture_output=True, timeout=60)
    log = run.stdout + "\n" + run.stderr
    (DECKS / (deck.stem + ".log")).write_text(log, encoding="utf-8")
    if run.returncode:
        raise SystemExit(f"ngspice failed for {deck.name}:\n{log[-5000:]}")

    values = {}
    for key in ("AGGR", "VICTIM"):
        for freq in FREQS:
            match = re.search(rf"(?im)^\s*{key}_{freq}\s*=\s*([-+0-9.eE]+)", log)
            if not match:
                raise SystemExit(f"Missing {key}_{freq} measurement in {deck.name}:\n{log[-3000:]}")
            values[f"{key}_{freq}"] = float(match.group(1))
    for freq in FREQS:
        isolation = values[f"VICTIM_{freq}"] - values[f"AGGR_{freq}"]
        if not math.isfinite(isolation):
            raise SystemExit(f"Non-finite crosstalk result in {deck.name} at {freq}")
        if isolation >= 0:
            raise SystemExit(f"Victim output is not below aggressor output in {deck.name} at {freq}: {isolation:.2f} dB")
        results.append((deck.stem, freq, isolation))
        print(f"{deck.stem} {freq} Hz: {isolation:.2f} dB", flush=True)

summary = DECKS / "SM57_DUAL_CHANNEL_SHARED_RAIL_CROSSTALK_SUMMARY_R0.1.csv"
with summary.open("w", encoding="utf-8") as f:
    f.write("case,frequency,crosstalk_relative_to_aggressor_dB\n")
    for case, freq, value in results:
        f.write(f"{case},{freq},{value:.3f}\n")
print("SM57 SHARED-RAIL CROSSTALK DIAGNOSTIC — all finite; victim below aggressor")
for case, freq, value in results:
    print(f"{case} {freq} Hz: {value:.2f} dB")
print("OPEN: this is rail-mediated coupling only; quad-package internal crosstalk and physical PCB parasitics remain unmodelled.")
