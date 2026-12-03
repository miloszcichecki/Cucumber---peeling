#!/usr/bin/env python3
"""Generate matched paired two-port fixtures for the R0.7 VIBRATO V4B dry/wet mix stage.

The canonical circuit and the immutable full-connected AC diagnostic source are never edited.
Six decks cover Zin, Zout and loaded H(f) with the reverb pedal muted and active.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/r0.7-v4b-mix-two-port"
if not OUT.is_absolute():
    OUT = ROOT / OUT
DATA = OUT / "data"
OUT.mkdir(parents=True, exist_ok=True)
DATA.mkdir(parents=True, exist_ok=True)

SOURCE = ROOT / "tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
base = SOURCE.read_text()

def once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise ValueError(f"{label}: expected exactly one occurrence, got {count}")
    return text.replace(old, new, 1)

def state_source(state):
    # The static AC diagnostic deck reduces the footswitch to a shunt resistor:
    # CLOSED-to-ground mutes the tank return; OPEN leaves it active.
    value = "0.1" if state == "MUTED" else "1G"
    name = "R_REVERB_MUTE_CLOSED" if state == "MUTED" else "R_REVERB_MUTE_OPEN"
    return once(base, "R_REVERB_MUTE_OPEN TANK_OUT 0 1G",
                f"{name} TANK_OUT 0 {value}",
                f"set reverb pedal {state} in static AC fixture")

def add_complex_measurements(text, kind, expression, state):
    prefix = f"{kind}_{state}"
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
        f"wrdata artifacts/r0.7-v4b-mix-two-port/data/AB763_R0.7_V4B_{kind}_{state}.dat "
        f"{prefix}_REAL {prefix}_IMAG {prefix}_MAG {prefix}_PHASE",
    ])
    anchor = "meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    return once(text, anchor, "\n".join(lines) + "\n" + anchor,
                f"insert {kind} {state} measurements")

def common_fixture(text, state, kind):
    text = once(text, "V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
                "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
                f"zero guitar AC stimulus for {kind} {state}")
    text = once(text, "ac dec 30 10 100k", "ac dec 60 1 1meg",
                f"361-point sweep for {kind} {state}")
    text = once(text,
        "wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
        "* Original full-path export omitted; paired-port data are exported separately.",
        f"remove original export for {kind} {state}")
    return text

def make_zin(state):
    text = common_fixture(state_source(state), state, "ZIN")
    # Isolate the V4B grid input from BOTH summing feeds while retaining V4B,
    # its 220k grid leak, shared cathode node E and downstream output loading.
    text = once(text,
        "R_REVERB_RETURN REV_WIPER V4BG 470k",
        "* ZIN fixture: disconnect the wet/reverb feed at V4BG.",
        f"disconnect wet summing feed ({state})")
    text = once(text,
        "R_V4B_DRY  VIB_DRY V4BG 3.3meg",
        "* ZIN fixture: disconnect the dry-feed resistor at V4BG.",
        f"disconnect dry resistor ({state})")
    text = once(text,
        "C_V4B_DRY  VIB_DRY V4BG 10p",
        "* ZIN fixture: disconnect the parallel dry-feed capacitor at V4BG.\nR_ZIN_DRY_DCREF VIB_DRY 0 1G\nI_ZIN 0 V4BG DC 0 AC 1",
        f"disconnect dry capacitor, add DC reference and inject normalized 1 A at V4BG ({state})")
    text = add_complex_measurements(text, "ZIN", "v(V4BG)", state)
    return text

def make_zout(state):
    text = common_fixture(state_source(state), state, "ZOUT")
    # Keep both summing feeds connected and AC-terminate the upstream guitar
    # source. Remove only the downstream coupling to the PI/intensity network.
    text = once(text,
        "C_V4B_OUTPUT V4BP INT_TOP 0.1u",
        "* ZOUT fixture: disconnect the downstream V4B plate load.\nI_ZOUT 0 V4BP DC 0 AC 1",
        f"disconnect output load and inject normalized 1 A at V4BP ({state})")
    text = add_complex_measurements(text, "ZOUT", "v(V4BP)", state)
    return text

def make_h(state):
    text = state_source(state)
    text = once(text, "ac dec 30 10 100k", "ac dec 60 1 1meg",
                f"361-point loaded H sweep ({state})")
    text = once(text,
        "wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
        "* Original full-path export omitted; loaded V4B H(f) is exported separately.",
        f"remove original export for H {state}")
    # Separate the loaded summing-node transfer, intrinsic V4B stage transfer,
    # and end-to-end transfer. Their complex product must close numerically.
    text = add_complex_measurements(text, "H_GRID", "v(V4BG)/v(JV1)", state)
    text = add_complex_measurements(text, "H_STAGE", "v(V4BP)/v(V4BG)", state)
    text = add_complex_measurements(text, "H_TOTAL", "v(V4BP)/v(JV1)", state)
    return text

decks = []
for state in ("MUTED", "ACTIVE"):
    decks.extend([
        (f"AB763_R0.7_V4B_ZIN_{state}_R0.1.cir", make_zin(state)),
        (f"AB763_R0.7_V4B_ZOUT_{state}_R0.1.cir", make_zout(state)),
        (f"AB763_R0.7_V4B_H_{state}_R0.1.cir", make_h(state)),
    ])

for name, content in decks:
    path = OUT / name
    path.write_text("* Paired V4B mix-stage diagnostic derivative; canonical R0.7 source is unchanged.\n" + content)
    print(path)
