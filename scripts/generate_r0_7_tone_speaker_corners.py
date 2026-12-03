#!/usr/bin/env python3
"""Generate R0.7 full-connected tone-control and speaker-proxy AC corner decks.

Only diagnostic derivatives are written. Canonical R0.7 circuits and R0.2
switch-state fixtures are read-only. Electrical fractions are not knob angles.
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/r0.7-tone-speaker-corners/decks"
OUT = OUT if OUT.is_absolute() else ROOT / OUT
DATA = OUT.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)
DATA.mkdir(parents=True, exist_ok=True)

CHANNELS = ("NORMAL", "VIBRATO")
TONE_CASES = (
    ("TREBLE_E10_225K_25K", "treble", {"top": "225k", "bottom": "25k"}),
    ("TREBLE_E50_125K_125K", "treble", {"top": "125k", "bottom": "125k"}),
    ("TREBLE_E80_50K_200K", "treble", {"top": "50k", "bottom": "200k"}),
    ("TREBLE_E90_25K_225K", "treble", {"top": "25k", "bottom": "225k"}),
    ("BASS_25K", "bass", {"value": "25k"}),
    ("BASS_225K", "bass", {"value": "225k"}),
    ("MIDDLE_1K", "middle", {"value": "1k"}),
    ("MIDDLE_9K", "middle", {"value": "9k"}),
)

def replace_once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        raise ValueError(f"{label}: expected exactly one occurrence, found {n}: {old}")
    return text.replace(old, new, 1)

def instrument(text, channel, stem):
    prefix = "NORM" if channel == "NORMAL" else "VIB"
    tw = "NTRW" if channel == "NORMAL" else "VTRW"
    plate = "PN1" if channel == "NORMAL" else "PV1"
    anchor = "meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k"
    measures = "\n".join((
        f"let tone_ratio = v({tw})/v({plate})",
        "let tone_db = 20*log10(mag(tone_ratio))",
        "let tone_phase = vp(tone_ratio)",
        f"let post_tone_ratio = v(OUT_HOT)/v({tw})",
        "let post_tone_db = 20*log10(mag(post_tone_ratio))",
        "meas ac TONE_100HZ FIND tone_db AT=100",
        "meas ac TONE_1KHZ FIND tone_db AT=1k",
        "meas ac TONE_10KHZ FIND tone_db AT=10k",
        "meas ac TONE_PHASE_1KHZ FIND tone_phase AT=1k",
        "meas ac POST_TONE_100HZ FIND post_tone_db AT=100",
        "meas ac POST_TONE_1KHZ FIND post_tone_db AT=1k",
        "meas ac POST_TONE_10KHZ FIND post_tone_db AT=10k",
    ))
    text = replace_once(text, anchor, anchor + "\n" + measures, stem + " two-boundary instrumentation")
    wr = re.compile(r"(?m)^wrdata\\s+\\S+\\.dat\\s+vdb\\(OUT_HOT\\)\\s+vp\\(OUT_HOT\\)\\s*$")
    text, n = wr.subn(f"wrdata artifacts/r0.7-tone-speaker-corners/data/{stem}.dat vdb(OUT_HOT) vp(OUT_HOT)", text)
    if n != 1:
        raise ValueError(f"{stem}: expected one output wrdata statement, found {n}")
    text = text.replace("set wr_singlescale\nset wr_vecnames", "set wr_singlescale\nset wr_vecnames", 1)
    return text

def make_tone(channel, case):
    label, kind, values = case
    source = ROOT / f"tests/AB763_FULL_R0.7_{channel}_4R_LOAD_AC_DIAG_R0.2.cir"
    text = source.read_text()
    p = "NORM" if channel == "NORMAL" else "VIB"
    stem = f"AB763_R0.7_{channel}_{label}_4R_AC_R0.1"
    if kind == "treble":
        top_node, wiper, lower_node = (("NTREBLE", "NTRW", "NBASS") if channel == "NORMAL" else ("VTREBLE", "VTRW", "VBASS"))
        text = replace_once(text, f"R_{p}_TREBLE_TOP {top_node} {wiper} 225k", f"R_{p}_TREBLE_TOP {top_node} {wiper} {values['top']}", stem + " Treble top")
        text = replace_once(text, f"R_{p}_TREBLE_BOTTOM {wiper} {lower_node} 25k", f"R_{p}_TREBLE_BOTTOM {wiper} {lower_node} {values['bottom']}", stem + " Treble bottom")
    elif kind == "bass":
        node = "NBASS" if channel == "NORMAL" else "VBASS"
        text = replace_once(text, f"R_{p}_BASS_POT {node} NMID 25k" if channel == "NORMAL" else f"R_{p}_BASS_POT {node} VMID 25k",
                            f"R_{p}_BASS_POT {node} {'NMID' if channel == 'NORMAL' else 'VMID'} {values['value']}", stem + " Bass")
    elif kind == "middle":
        node = "NMID" if channel == "NORMAL" else "VMID"
        text = replace_once(text, f"R_{p}_MID_POT {node} 0 1k", f"R_{p}_MID_POT {node} 0 {values['value']}", stem + " Middle")
    text = instrument(text, channel, stem)
    text = f"* Electrical resistor corner {label}; not a mechanical A-taper knob percentage.\n" + text
    path = OUT / f"{stem}.cir"
    path.write_text(text)
    return {"name": stem, "channel": channel, "kind": kind, "case": label,
            "load": "4 ohm resistive diagnostic control", "deck": str(path.relative_to(ROOT))}

def make_speaker(channel, rm):
    source = ROOT / f"tests/AB763_FULL_R0.7_{channel}_AC_DIAG_R0.2.cir"
    text = source.read_text()
    tag = "42P5" if rm == "42.5" else "38P8"
    stem = f"AB763_R0.7_{channel}_SPEAKER_RM{tag}_AC_R0.1"
    for idx in (1, 2):
        text = replace_once(text, f"R_SPK{idx}_MOT SPK{idx}B OUT_RETURN 42.5",
                            f"R_SPK{idx}_MOT SPK{idx}B OUT_RETURN {rm}", stem + f" driver {idx} Rm")
    text = instrument(text, channel, stem)
    text = f"* Speaker proxy corner: Rm={rm} ohm per driver; all other proxy parameters unchanged.\n" + text
    path = OUT / f"{stem}.cir"
    path.write_text(text)
    return {"name": stem, "channel": channel, "kind": "speaker-Rm", "case": f"{rm} ohm per driver",
            "load": "two-speaker C12N-derived impedance proxy", "deck": str(path.relative_to(ROOT))}

manifest = []
for ch in CHANNELS:
    for case in TONE_CASES:
        manifest.append(make_tone(ch, case))
    manifest.append(make_speaker(ch, "42.5"))
    manifest.append(make_speaker(ch, "38.8"))

(OUT.parent / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(f"Generated {len(manifest)} R0.7 diagnostic decks in {OUT}")
