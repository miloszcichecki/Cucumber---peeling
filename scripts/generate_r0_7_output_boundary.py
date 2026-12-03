#!/usr/bin/env python3
"""Generate full-connected R0.7 VIBRATO output-quartet / OT / speaker fixtures."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/r0.7-output-boundary"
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
                "* Output diagnostic: Normal-channel mixer feed isolated; Vibrato only.\nR_OUT_NORM_DCREF NORM_DRY 0 1G",
                f"isolate Normal mixer feed ({label})")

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
        "* Original full-path export omitted; output-boundary data are exported separately.",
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
        f"wrdata artifacts/r0.7-output-boundary/data/AB763_R0.7_OUTPUT_{kind}.dat "
        f"{prefix}_REAL {prefix}_IMAG {prefix}_MAG {prefix}_PHASE",
    ])
    anchor = "meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    return once(text, anchor, "\n".join(lines) + "\n" + anchor,
                f"insert {kind} measurements")

def common(text, label):
    text = no_normal_feed(text, label)
    text = sweep(text, label)
    text = remove_original_export(text, label)
    return text

def make_zin_grid():
    s = common(base, "ZIN_GRID_DIFF")
    s = zero_input(s, "ZIN_GRID_DIFF")
    s = once(s, "C_PI_HOT PPI_HOT GHB 0.1u",
             "* ZIN fixture: isolate output-quartet grids from the PI source.",
             "disconnect hot PI coupling")
    s = once(s, "C_PI_COLD PPI_COLD GCB 0.1u",
             "* ZIN fixture: disconnect cold PI coupling.\nI_ZIN_GRID GCB GHB DC 0 AC 1",
             "disconnect cold PI coupling and inject differential grid current")
    s = add_data(s, "ZIN_GRID_DIFF", "v(GHB)-v(GCB)")
    return s

def make_zout_primary():
    s = common(base, "ZOUT_PRIMARY_DIFF")
    s = zero_input(s, "ZOUT_PRIMARY_DIFF")
    s = once(s, "C_NFB_GRID NFB PPI_G2 0.1u",
             "C_NFB_GRID NFB PPI_G2 0.1u\nI_ZOUT_PRIMARY P_COLD P_HOT DC 0 AC 1",
             "inject differential current at OT primary plate buses")
    s = add_data(s, "ZOUT_PRIMARY_DIFF", "v(P_HOT)-v(P_COLD)")
    return s

SPEAKER_LINES = (
    "R_SPK1_VOICE OUT_HOT SPK1A 6.05",
    "L_SPK1_VOICE SPK1A SPK1B 0.9mH",
    "R_SPK1_MOT SPK1B OUT_RETURN 42.5",
    "L_SPK1_MOT SPK1B OUT_RETURN 7.221mH",
    "C_SPK1_MOT SPK1B OUT_RETURN 273.28u",
    "R_SPK2_VOICE OUT_HOT SPK2A 6.05",
    "L_SPK2_VOICE SPK2A SPK2B 0.9mH",
    "R_SPK2_MOT SPK2B OUT_RETURN 42.5",
    "L_SPK2_MOT SPK2B OUT_RETURN 7.221mH",
    "C_SPK2_MOT SPK2B OUT_RETURN 273.28u",
)

def make_zout_secondary(open_load):
    label = "ZOUT_SECONDARY_OPEN" if open_load else "ZOUT_SECONDARY_LOADED"
    s = common(base, label)
    s = zero_input(s, label)
    if open_load:
        for line in SPEAKER_LINES:
            s = once(s, line, f"* Speaker disconnected for open-load output impedance: {line}",
                     f"disconnect {line.split()[0]}")
    s = once(s, "C_NFB_GRID NFB PPI_G2 0.1u",
             "C_NFB_GRID NFB PPI_G2 0.1u\nI_ZOUT_SECONDARY OUT_RETURN OUT_HOT DC 0 AC 1",
             f"inject output-secondary current ({label})")
    s = add_data(s, label, "v(OUT_HOT)-v(OUT_RETURN)")
    return s

def make_h():
    s = common(base, "loaded output transfer")
    s = add_data(s, "H_GRID", "(v(GHB)-v(GCB))/(v(PPI_HOT)-v(PPI_COLD))")
    s = add_data(s, "H_POWER", "(v(P_HOT)-v(P_COLD))/(v(GHB)-v(GCB))")
    s = add_data(s, "H_OT", "(v(OUT_HOT)-v(OUT_RETURN))/(v(P_HOT)-v(P_COLD))")
    s = add_data(s, "H_TOTAL", "(v(OUT_HOT)-v(OUT_RETURN))/(v(PPI_HOT)-v(PPI_COLD))")
    return s

decks = [
    ("AB763_R0.7_OUTPUT_ZIN_GRID_DIFF_R0.1.cir", make_zin_grid()),
    ("AB763_R0.7_OUTPUT_ZOUT_PRIMARY_DIFF_R0.1.cir", make_zout_primary()),
    ("AB763_R0.7_OUTPUT_ZOUT_SECONDARY_OPEN_R0.1.cir", make_zout_secondary(True)),
    ("AB763_R0.7_OUTPUT_ZOUT_SECONDARY_LOADED_R0.1.cir", make_zout_secondary(False)),
    ("AB763_R0.7_OUTPUT_H_R0.1.cir", make_h()),
]
for name, content in decks:
    path = OUT / name
    path.write_text("* Full-connected R0.7 VIBRATO output-boundary diagnostic derivative; canonical deck unchanged.\n" + content)
    print(path)
