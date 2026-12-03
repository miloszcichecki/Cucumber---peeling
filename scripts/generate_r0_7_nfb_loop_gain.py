#!/usr/bin/env python3
"""Generate a series-injection NFB return-ratio fixture for R0.7 VIBRATO."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/r0.7-nfb-loop"
if not OUT.is_absolute():
    OUT = ROOT / OUT
(OUT / "data").mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
SOURCE = ROOT / "tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
s = SOURCE.read_text()

def once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return text.replace(old, new, 1)

# Isolate the Normal mixer source; retain the factory shared-cathode reference.
s = once(s, "R_NORM_MIX NORM_DRY MIX 220k",
         "* NFB loop fixture: Normal mixer feed isolated; Vibrato only.\nR_NFB_NORM_DCREF NORM_DRY 0 1G",
         "isolate Normal mixer feed")
# Zero the guitar input so the only AC stimulus is the loop-injection source.
s = once(s, "V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
         "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
         "zero external Vibrato input")
# Series injection source at the output-to-feedback-network break. DC remains 0 V.
s = once(s, "R_NFB_820 OUT_HOT NFB 820",
         "V_NFB_LOOP_TEST OUT_HOT NFB_FB DC 0 AC 1\nR_NFB_820 NFB_FB NFB 820",
         "insert series NFB loop test source")
s = once(s, "ac dec 30 10 100k", "ac dec 60 1 1meg",
         "361-point NFB loop sweep")
s = once(s,
    "wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
    "* Original full-path export omitted; NFB return-ratio data are exported separately.",
    "remove original output export")

lines = [
    "let T_NFB = v(OUT_HOT)/v(NFB_FB)",
    "let T_NFB_REAL = real(T_NFB)",
    "let T_NFB_IMAG = imag(T_NFB)",
    "let T_NFB_MAG = mag(T_NFB)",
    "let T_NFB_PHASE = vp(T_NFB)",
]
for freq, label in ((100, "100HZ"), (1000, "1KHZ"), (10000, "10KHZ")):
    lines.extend([
        f"meas ac T_NFB_REAL_{label} FIND T_NFB_REAL AT={freq}",
        f"meas ac T_NFB_IMAG_{label} FIND T_NFB_IMAG AT={freq}",
        f"meas ac T_NFB_MAG_{label} FIND T_NFB_MAG AT={freq}",
        f"meas ac T_NFB_PHASE_{label} FIND T_NFB_PHASE AT={freq}",
    ])
lines.extend([
    "set wr_singlescale",
    "set wr_vecnames",
    "wrdata artifacts/r0.7-nfb-loop/data/AB763_R0.7_NFB_LOOP_RETURN_RATIO.dat T_NFB_REAL T_NFB_IMAG T_NFB_MAG T_NFB_PHASE",
])
anchor = "meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
s = once(s, anchor, "\n".join(lines) + "\n" + anchor,
         "insert NFB return-ratio measurements")

out = OUT / "AB763_R0.7_NFB_LOOP_RETURN_RATIO_R0.1.cir"
out.write_text("* Series-injection NFB loop diagnostic derivative; canonical R0.7 deck unchanged.\n" + s)
print(out)
