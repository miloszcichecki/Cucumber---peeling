#!/usr/bin/env python3
"""Generate full-connected VIBRATO PI boundary fixtures for R0.7.

The NORMAL mixer feed is isolated in every derivative; the factory shared
cathode reference remains in the immutable source deck. NFB and both output
legs remain connected for loaded output-impedance and transfer measurements.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/r0.7-pi-boundary"
if not OUT.is_absolute():
    OUT = ROOT / OUT
(OUT / "data").mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
SOURCE = ROOT / "tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
base = SOURCE.read_text()

def once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return text.replace(old, new, 1)

def no_normal_feed(text, label):
    return once(text, "R_NORM_MIX NORM_DRY MIX 220k",
                "* PI diagnostic: Normal-channel mixer feed isolated; Vibrato only.\\nR_PI_NORM_DCREF NORM_DRY 0 1G",
                f"isolate Normal mixer feed and DC-reference its floating output ({label})")

def zero_input(text, label):
    return once(text, "V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
                "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
                f"zero Vibrato AC source ({label})")

def sweep(text, label):
    return once(text, "ac dec 30 10 100k", "ac dec 60 1 1meg",
                f"361-point sweep ({label})")

def remove_original_export(text, label):
    return once(text,
        "wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
        "* Original full-path export omitted; PI boundary data are exported separately.",
        f"remove original export ({label})")

def add_data(text, kind, expression):
    prefix = kind
    lines = [
        f"let {prefix} = {expression}",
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
        f"wrdata artifacts/r0.7-pi-boundary/data/AB763_R0.7_PI_{kind}.dat "
        f"{prefix}_REAL {prefix}_IMAG {prefix}_MAG {prefix}_PHASE",
    ])
    anchor = "meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    return once(text, anchor, "\n".join(lines) + "\n" + anchor,
                f"insert {kind} measurements")

def make_zin():
    s = no_normal_feed(base, "ZIN")
    s = zero_input(s, "ZIN")
    s = once(s, "R_VIBRATO_MIX INT_WIPER MIX 220k",
             "* PI Zin fixture: disconnect upstream Vibrato mixer feed.\nR_ZIN_MIX_DCREF MIX 0 1G\nI_ZIN 0 MIX DC 0 AC 1",
             "isolate Vibrato feed and inject normalized 1 A at MIX")
    s = sweep(s, "ZIN")
    s = remove_original_export(s, "ZIN")
    s = add_data(s, "ZIN", "v(MIX)")
    return s

def make_zout(kind, source_nodes):
    s = no_normal_feed(base, kind)
    s = zero_input(s, kind)
    if kind == "ZOUT_HOT":
        inject = "I_ZOUT_HOT 0 PPI_HOT DC 0 AC 1"
        expr = "v(PPI_HOT)"
    elif kind == "ZOUT_COLD":
        inject = "I_ZOUT_COLD 0 PPI_COLD DC 0 AC 1"
        expr = "v(PPI_COLD)"
    elif kind == "ZOUT_DIFF":
        # Current is delivered into HOT and returned from COLD.
        inject = "I_ZOUT_DIFF PPI_COLD PPI_HOT DC 0 AC 1"
        expr = "v(PPI_HOT)-v(PPI_COLD)"
    else:
        raise ValueError(kind)
    anchor = "C_NFB_GRID NFB PPI_G2 0.1u"
    s = once(s, anchor, anchor + "\n" + inject,
             f"inject {kind} test current")
    s = sweep(s, kind)
    s = remove_original_export(s, kind)
    s = add_data(s, kind, expr)
    return s

def make_h():
    s = no_normal_feed(base, "H")
    s = sweep(s, "loaded H")
    s = remove_original_export(s, "loaded H")
    # Keep both PI branches, both output-tube loads, OT/speaker and NFB closed.
    s = add_data(s, "H_GRID", "v(PPI_G7)/v(MIX)")
    s = add_data(s, "H_HOT", "v(PPI_HOT)/v(PPI_G7)")
    s = add_data(s, "H_COLD", "v(PPI_COLD)/v(PPI_G7)")
    s = add_data(s, "H_DIFF", "(v(PPI_HOT)-v(PPI_COLD))/v(PPI_G7)")
    s = add_data(s, "H_TOTAL", "(v(PPI_HOT)-v(PPI_COLD))/v(MIX)")
    return s

decks = [
    ("AB763_R0.7_PI_ZIN_R0.1.cir", make_zin()),
    ("AB763_R0.7_PI_ZOUT_HOT_R0.1.cir", make_zout("ZOUT_HOT", None)),
    ("AB763_R0.7_PI_ZOUT_COLD_R0.1.cir", make_zout("ZOUT_COLD", None)),
    ("AB763_R0.7_PI_ZOUT_DIFF_R0.1.cir", make_zout("ZOUT_DIFF", None)),
    ("AB763_R0.7_PI_H_R0.1.cir", make_h()),
]
for name, content in decks:
    path = OUT / name
    path.write_text("* Full-connected R0.7 VIBRATO PI diagnostic derivative; canonical deck unchanged.\n" + content)
    print(path)
