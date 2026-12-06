#!/usr/bin/env python3
"""Check the rounded CAB-FENDER HP1/HP2/LP4 candidate AC deck."""
from __future__ import annotations
import math
import re
import sys
from pathlib import Path

ROW = re.compile(r"^\s*(\d+)\s+([0-9.eE+-]+)\s+([0-9.eE+-]+)\s+([0-9.eE+-]+)\s*$")

def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

def main() -> None:
    if len(sys.argv) != 2:
        fail("usage: check_cab_fender_rc_ac.py NGSPICE_LOG")
    rows = []
    for line in Path(sys.argv[1]).read_text(errors="replace").splitlines():
        m = ROW.match(line)
        if m:
            rows.append((float(m.group(2)), float(m.group(3)), float(m.group(4))))
    if len(rows) != 401:
        fail(f"expected 401 AC rows, found {len(rows)}")
    def at(f):
        return min(rows, key=lambda x: abs(x[0]-f))
    # Rounded section gains: (1+12.4/10)*(1+1.5/10)*(1+12.4/10)
    expected_twin = 20*math.log10((2.24*1.15*2.24)*(2260.0/(2260.0+100.0)))
    expected_bass = 20*math.log10((2.27*1.15*2.24)*(2260.0/(2260.0+100.0)))
    row = at(1000)
    if abs(row[1]-expected_twin) > 0.25:
        fail(f"Twin 1 kHz passband gain {row[1]:.3f} dB; expected {expected_twin:.3f} dB")
    if abs(row[2]-expected_bass) > 0.20:
        fail(f"Bassman 1 kHz passband gain {row[2]:.3f} dB; expected {expected_bass:.3f} dB")
    if not (row[1] > 14.5 and row[2] > 14.5):
        fail("unexpectedly low 1 kHz passband gain")
    if at(20000)[1] > row[1]-20 or at(20000)[2] > row[2]-20:
        fail("LP4 high-frequency attenuation is insufficient")
    if at(20)[1] > row[1]-20 or at(20)[2] > row[2]-20:
        fail("LF high-pass attenuation is insufficient")
    print("PASS: rounded HP1/HP2/LP4 candidate networks execute and meet gain/roll-off checks")
    print(f"Twin: 1 kHz {row[1]:.3f} dB; 20 Hz {at(20)[1]:.3f} dB; 20 kHz {at(20000)[1]:.3f} dB")
    print(f"Bassman: 1 kHz {row[2]:.3f} dB; 20 Hz {at(20)[2]:.3f} dB; 20 kHz {at(20000)[2]:.3f} dB")
    print("Scope: ideal-op-amp HP1/HP2/LP4 sections only; low-mid/presence, real op-amp and cabinet validation remain open.")

if __name__ == "__main__":
    main()
