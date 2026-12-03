#!/usr/bin/env python3
"""Generate full-connected AB763 tone-control and speaker-proxy corner decks.

All generated files are diagnostic derivatives. Canonical R0.6 decks are read-only.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/tone-speaker-corners/decks"
OUT = OUT if OUT.is_absolute() else ROOT / OUT
DATA = OUT.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)
DATA.mkdir(parents=True, exist_ok=True)

CHANNELS = ("NORMAL", "VIBRATO")
CONTROL_CASES = (
    ("TREBLE_E10", "treble", {"top": "225k", "bottom": "25k"}),
    ("TREBLE_E80", "treble", {"top": "50k", "bottom": "200k"}),
    ("TREBLE_E90", "treble", {"top": "25k", "bottom": "225k"}),
    ("BASS_E10", "bass", {"value": "25k"}),
    ("BASS_E90", "bass", {"value": "225k"}),
    ("MIDDLE_E10", "middle", {"value": "1k"}),
    ("MIDDLE_E90", "middle", {"value": "9k"}),
)

def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise ValueError(f"{label}: expected exactly one occurrence, found {count}: {old}")
    return text.replace(old, new, 1)

def instrument(text: str, channel: str, stem: str) -> str:
    tw = "NTRW" if channel == "NORMAL" else "VTRW"
    plate = "PN1" if channel == "NORMAL" else "PV1"
    anchor = "meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k"
    block = "\n".join((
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
    text = replace_once(text, anchor, anchor + "\n" + block, stem + " measurement instrumentation")
    wr = re.compile(r"(?m)^wrdata\s+\S+\.dat\s+vdb\(OUT_HOT\)\s+vp\(OUT_HOT\)\s*$")
    text, n = wr.subn(f"wrdata artifacts/tone-speaker-corners/data/{stem}.dat vdb(OUT_HOT) vp(OUT_HOT)", text)
    if n != 1:
        raise ValueError(f"{stem}: expected one wrdata command, found {n}")
    text = re.sub(r"(?m)^echo === END COMPLETE.*$", f"echo === END TONE/SPEAKER CORNER {stem} ===", text)
    return text

def make_control(channel: str, case: tuple) -> dict:
    label, control, values = case
    source = ROOT / f"tests/AB763_FULL_R0.6_{channel}_4R_LOAD_AC_DIAG_R0.1.cir"
    text = source.read_text()
    prefix = "NORM" if channel == "NORMAL" else "VIB"
    stem = f"AB763_FULL_R0.6_{channel}_{label}_4R_AC_DIAG_R0.1"
    if control == "treble":
        old_top = f"R_{prefix}_TREBLE_TOP " + ("NTREBLE NTRW 200k" if channel == "NORMAL" else "VTREBLE VTRW 200k")
        old_bottom = f"R_{prefix}_TREBLE_BOTTOM " + ("NTRW 0 50k" if channel == "NORMAL" else "VTRW 0 50k")
        new_top = f"R_{prefix}_TREBLE_TOP " + ("NTREBLE NTRW " if channel == "NORMAL" else "VTREBLE VTRW ") + values["top"]
        new_bottom = f"R_{prefix}_TREBLE_BOTTOM " + ("NTRW 0 " if channel == "NORMAL" else "VTRW 0 ") + values["bottom"]
        text = replace_once(text, old_top, new_top, stem + " Treble upper")
        text = replace_once(text, old_bottom, new_bottom, stem + " Treble lower")
    elif control == "bass":
        node = "NBASS" if channel == "NORMAL" else "VBASS"
        old = f"R_{prefix}_BASS_POT {node} 0 125k"
        new = f"R_{prefix}_BASS_POT {node} 0 {values['value']}"
        text = replace_once(text, old, new, stem + " Bass")
    elif control == "middle":
        node = "NMID" if channel == "NORMAL" else "VMID"
        old = f"R_{prefix}_MID_POT {node} 0 5k"
        new = f"R_{prefix}_MID_POT {node} 0 {values['value']}"
        text = replace_once(text, old, new, stem + " Middle")
    text = instrument(text, channel, stem)
    text = f"* Electrical-position corner: {label}; not a mechanical A-taper knob percentage.\n" + text
    path = OUT / f"{stem}.cir"
    path.write_text(text)
    return {"name": stem, "channel": channel, "type": control, "case": label, "load": "constant 4 ohm diagnostic control", "deck": str(path.relative_to(ROOT))}

def make_speaker_corner(channel: str) -> dict:
    source = ROOT / f"tests/AB763_FULL_R0.6_{channel}_AC_DIAG_R0.1.cir"
    text = source.read_text()
    stem = f"AB763_FULL_R0.6_{channel}_SPEAKER_RM38P8_AC_DIAG_R0.1"
    text = replace_once(text, "R_SPK1_MOT SPK1B OUT_RETURN 42.5", "R_SPK1_MOT SPK1B OUT_RETURN 38.8", stem + " speaker 1 Rm")
    text = replace_once(text, "R_SPK2_MOT SPK2B OUT_RETURN 42.5", "R_SPK2_MOT SPK2B OUT_RETURN 38.8", stem + " speaker 2 Rm")
    text = instrument(text, channel, stem)
    text = "* Speaker proxy corner: Rm=38.8 ohm per driver; Re/Le/Fs and other parameters unchanged.\n" + text
    path = OUT / f"{stem}.cir"
    path.write_text(text)
    return {"name": stem, "channel": channel, "type": "speaker Rm corner", "case": "38.8 ohm per driver", "load": "two-speaker C12N-derived proxy", "deck": str(path.relative_to(ROOT))}

manifest = []
for channel in CHANNELS:
    for case in CONTROL_CASES:
        manifest.append(make_control(channel, case))
    manifest.append(make_speaker_corner(channel))

(OUT.parent / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(f"Generated {len(manifest)} full-connected diagnostic decks in {OUT}")
