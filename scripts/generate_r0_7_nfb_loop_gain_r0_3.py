#!/usr/bin/env python3
"""Generate extended 1 Hz–100 MHz matched NFB loop fixtures (R0.3)."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/r0.7-nfb-loop-r0.3"
if not OUT.is_absolute():
    OUT = ROOT / OUT
(OUT / "data").mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
SOURCE = ROOT / "tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
BASE = SOURCE.read_text()

def once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return text.replace(old, new, 1)

def add_measurements(text, state):
    prefix = f"T_NFB_{state}"
    lines = [
        f"let {prefix} = v(OUT_HOT)/v(NFB_FB)",
        f"let {prefix}_REAL = real({prefix})",
        f"let {prefix}_IMAG = imag({prefix})",
        f"let {prefix}_MAG = mag({prefix})",
        f"let {prefix}_PHASE = vp({prefix})",
    ]
    for freq, label in ((100, "100HZ"), (1000, "1KHZ"), (10000, "10KHZ")):
        lines.extend([
            f"meas ac {prefix}_REAL_{label} FIND {prefix}_REAL AT={freq}",
            f"meas ac {prefix}_IMAG_{label} FIND {prefix}_IMAG AT={freq}",
            f"meas ac {prefix}_MAG_{label} FIND {prefix}_MAG AT={freq}",
            f"meas ac {prefix}_PHASE_{label} FIND {prefix}_PHASE AT={freq}",
        ])
    lines.extend([
        "set wr_singlescale",
        "set wr_vecnames",
        f"wrdata artifacts/r0.7-nfb-loop-r0.3/data/AB763_R0.7_NFB_LOOP_{state}.dat "
        f"{prefix}_REAL {prefix}_IMAG {prefix}_MAG {prefix}_PHASE",
    ])
    anchor = "meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    return once(text, anchor, "\n".join(lines) + "\n" + anchor,
                f"insert {state} return-ratio measurements")

def make_deck(state):
    s = BASE
    if state == "TREM_OFF":
        s = once(s, "R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1",
                 "R_VIBRATO_ENABLE_OPEN TFOOT 0 1G",
                 "disable tremolo oscillator for stable NFB baseline")
    elif state == "TREM_ON":
        if s.count("R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1") != 1:
            raise ValueError("TREM_ON static switch shunt not found exactly once")
    else:
        raise ValueError(state)

    s = once(s, "R_NORM_MIX NORM_DRY MIX 220k",
             "* NFB loop fixture: Normal mixer feed isolated; Vibrato only.\nR_NFB_NORM_DCREF NORM_DRY 0 1G",
             f"isolate Normal mixer feed ({state})")
    s = once(s, "V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
             "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
             f"zero external Vibrato input ({state})")
    s = once(s, "R_NFB_820 OUT_HOT NFB 820",
             "V_NFB_LOOP_TEST OUT_HOT NFB_FB DC 0 AC 1\nR_NFB_820 NFB_FB NFB 820",
             f"insert series loop test source ({state})")
    s = once(s, "ac dec 30 10 100k", "ac dec 60 1 100meg",
             f"481-point extended sweep ({state})")
    s = once(s,
        "wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
        "* Original full-path export omitted; NFB return-ratio data are exported separately.",
        f"remove original export ({state})")
    s = add_measurements(s, state)
    out = OUT / f"AB763_R0.7_NFB_LOOP_{state}_R0.3.cir"
    out.write_text("* Extended series-injection NFB loop diagnostic; canonical R0.7 deck unchanged.\n" + s)
    print(out)

for state in ("TREM_OFF", "TREM_ON"):
    make_deck(state)
