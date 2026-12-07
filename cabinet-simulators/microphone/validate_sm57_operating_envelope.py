#!/usr/bin/env python3
"""Transient headroom and capacitive-load ringing screen for the SM57 TLE2074 candidate."""
from pathlib import Path
import math
import os
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE / "SM57_ACTIVE_MFB_TLE2074_TI_SLOJ114_R0.1.cir"
NGSPICE = os.environ.get("NGSPICE", "ngspice")
STAGES = ("BUFOUT", "MFB1RAW", "MFB1BUF", "SUM1",
          "MFB2RAW", "MFB2BUF", "SUM2", "OUT")
LEVELS = ((120, 31.9e-3), (130, 100.95e-3), (140, 319.2e-3))
FREQUENCIES = (1000, 5360, 10513)
MAX_STAGE_PEAK_V = 9.5
MAX_TAIL_PP_V = 5e-3

def run_deck(deck_text, label):
    fd, name = tempfile.mkstemp(prefix=f"sm57_{label}_", suffix=".cir", dir=HERE)
    os.close(fd)
    path = Path(name)
    try:
        path.write_text(deck_text)
        result = subprocess.run([NGSPICE, "-b", str(path)], cwd=HERE,
                                text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, timeout=120)
        if result.returncode:
            raise RuntimeError(f"{label}: ngspice exited {result.returncode}\\n{result.stdout[-5000:]}")
        return result.stdout
    finally:
        path.unlink(missing_ok=True)

def measurement(log, name):
    match = re.search(rf"(?im)^\\s*{re.escape(name)}\\s*=\\s*([-+]?(?:\\d+(?:\\.\\d*)?|\\.\\d+)(?:e[-+]?\\d+)?)", log)
    if not match:
        raise RuntimeError(f"missing measurement {name}; ngspice tail:\\n{log[-3000:]}")
    return float(match.group(1))

base = BASE.read_text()
source_pattern = "VSRC SRC 0 DC 0 AC 1 SIN(0 100m 1k)"
if source_pattern not in base:
    raise SystemExit("FAIL: expected TLE2074 source line changed; inspect deck before continuing")

print("SM57 TLE2074AIN operating-envelope screen")
print("Input levels are open-circuit SM57-equivalent RMS voltages; source remains 310 ohm / load 102 kohm.")
failures = []
for spl, vrms in LEVELS:
    vpeak = vrms * math.sqrt(2.0)
    for freq in FREQUENCIES:
        deck = base.replace(source_pattern,
                            f"VSRC SRC 0 DC 0 AC 1 SIN(0 {vpeak:.9g} {freq})")
        deck = deck.replace("tran 2u 20m 0 2u", "tran 1u 8m 0 1u")
        deck = deck.replace("FROM=5m TO=20m", "FROM=4m TO=8m")
        insert = "\\n".join(
            f"meas tran {node}_MAX MAX v({node}) FROM=4m TO=8m\\n"
            f"meas tran {node}_MIN MIN v({node}) FROM=4m TO=8m"
            for node in STAGES
        )
        deck = deck.replace("meas tran VOUT_MIN MIN v(OUT) FROM=4m TO=8m",
                            "meas tran VOUT_MIN MIN v(OUT) FROM=4m TO=8m\\n" + insert)
        log = run_deck(deck, f"level_{spl}_{freq}")
        peaks = {}
        for node in STAGES:
            hi = measurement(log, f"{node}_MAX")
            lo = measurement(log, f"{node}_MIN")
            peaks[node] = max(abs(hi), abs(lo))
        worst_node = max(peaks, key=peaks.get)
        worst = peaks[worst_node]
        print(f"{spl} dB SPL eq @ {freq} Hz: worst {worst_node}={worst:.4f} Vpk")
        if worst >= MAX_STAGE_PEAK_V:
            failures.append(f"headroom {spl} dB/{freq} Hz: {worst_node} reaches {worst:.4f} Vpk")

print("Capacitive-load pulse/ringing screen (100 mV pulse, 100 kohm load)")
for cap in ("0", "100p", "470p", "1n"):
    deck = base.replace(source_pattern,
                        "VSRC SRC 0 DC 0 AC 0 PULSE(0 100m 1m 1u 1u 20u 10m)")
    deck = deck.replace("RLOAD_OUT OUT 0 100k",
                        f"RLOAD_OUT OUT 0 100k\\nCLOAD OUT 0 {cap}")
    # Keep only OP and transient commands: the pulse deck is not an AC response run.
    start = deck.index(".control")
    end = deck.index(".endc", start)
    control = """ .control
set noaskquit
op
tran 1u 8m 0 1u
meas tran TAIL_MAX MAX v(OUT) FROM=5m TO=8m
meas tran TAIL_MIN MIN v(OUT) FROM=5m TO=8m
.endc""".strip()
    deck = deck[:start] + control + deck[end + len(".endc"):]
    log = run_deck(deck, f"cload_{cap}")
    hi = measurement(log, "TAIL_MAX")
    lo = measurement(log, "TAIL_MIN")
    pp = hi - lo
    print(f"Cload={cap}: late tail p-p={pp*1e3:.3f} mV")
    if pp >= MAX_TAIL_PP_V:
        failures.append(f"capacitive-load tail {cap}: {pp*1e3:.3f} mV p-p")

if failures:
    for failure in failures:
        print("FAIL:", failure)
    raise SystemExit("FAIL: SM57 TLE2074 operating-envelope screen")
print("PASS: all tested stages remain below 9.5 Vpk and output tail remains below 5 mV p-p")
