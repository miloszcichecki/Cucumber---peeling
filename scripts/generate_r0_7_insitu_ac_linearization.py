#!/usr/bin/env python3
"""Generate full-connected AC-vs-transient linearization diagnostic decks.

The static AC operating point is retained. The tremolo LDR is frozen at the
measured R0.7 AC operating-point resistance and the oscillator is disabled so
the transient comparison tests the zero-centred audio path, not LFO modulation.
No acceptance threshold is encoded here; results are for review.
"""
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/tube-ac-linearization/decks"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
DATA=OUT.parent/"data"
OUT.mkdir(parents=True,exist_ok=True)
DATA.mkdir(parents=True,exist_ok=True)

AMPLITUDES=(("0P5MV","0.0005"),("1MV","0.001"),("5MV","0.005"))
CHANNELS=("NORMAL","VIBRATO")

def replace_once(text,old,new,label):
    n=text.count(old)
    if n!=1: raise ValueError(f"{label}: expected one occurrence, found {n}: {old}")
    return text.replace(old,new,1)

def set_sine(text,source,amplitude,stem):
    lines=text.splitlines()
    ix=[i for i,line in enumerate(lines) if line.startswith(source+" ")]
    if len(ix)!=1: raise ValueError(f"{stem}: expected one {source} line, found {len(ix)}")
    if "SIN(0 0.01 1000)" not in lines[ix[0]]:
        raise ValueError(f"{stem}: expected the baseline 10 mV SIN source for {source}")
    lines[ix[0]]=lines[ix[0]].replace("SIN(0 0.01 1000)",f"SIN(0 {amplitude} 1000)")
    return "\n".join(lines)+"\n"

def generate(channel,amp_label,amp):
    source=ROOT/f"tests/AB763_FULL_R0.7_{channel}_AC_DIAG_R0.2.cir"
    text=source.read_text()
    stem=f"AB763_FULL_R0.7_{channel}_INSITU_AC_LINEARIZATION_{amp_label}_R0.1"
    active="V_NORM_IN" if channel=="NORMAL" else "V_VIB_IN"
    inactive="V_VIB_IN" if channel=="NORMAL" else "V_NORM_IN"
    text=set_sine(text,active,amp,stem)
    text=set_sine(text,inactive,"0",stem)
    text=replace_once(text,"V_VIBRATO_PEDAL VIB_PEDAL 0 DC 1","V_VIBRATO_PEDAL VIB_PEDAL 0 DC 0",stem+" oscillator disable")
    text=replace_once(text,"R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1","R_VIBRATO_ENABLE_OPEN TFOOT 0 1G",stem+" fixed oscillator open")
    text=replace_once(text,"B_LDR INT_WIPER 0 I=V(INT_WIPER)/V(LDR_STATE)","R_LDR_FIXED INT_WIPER 0 3.41737061Meg",stem+" frozen LDR")
    lines=text.splitlines()
    wr=[i for i,line in enumerate(lines) if line.startswith("wrdata ") and "vdb(OUT_HOT)" in line and "vp(OUT_HOT)" in line]
    if len(wr)!=1: raise ValueError(f"{stem}: expected one AC wrdata command, found {len(wr)}")
    acpath=f"artifacts/tube-ac-linearization/data/{stem}-ac.dat"
    lines[wr[0]]=f"wrdata {acpath} vdb(OUT_HOT) vp(OUT_HOT)"
    input_node="JN1" if channel=="NORMAL" else "JV1"
    tranblock=[
        "* Frozen-state transient amplitude comparison against the same AC operating point.",
        "tran 10u 500m 0 10u",
        "meas tran OUT_MAX MAX v(OUT_HOT) FROM=400m TO=500m",
        "meas tran OUT_MIN MIN v(OUT_HOT) FROM=400m TO=500m",
        f"meas tran IN_MAX MAX v({input_node}) FROM=400m TO=500m",
        f"meas tran IN_MIN MIN v({input_node}) FROM=400m TO=500m",
        "print OUT_MAX OUT_MIN IN_MAX IN_MIN",
        f"wrdata artifacts/tube-ac-linearization/data/{stem}-transient.dat v(OUT_HOT) v({input_node})",
    ]
    end=f"echo === END COMPLETE R0.7 {channel} AC DIAGNOSTIC ==="
    if lines.count(end)!=1: raise ValueError(f"{stem}: expected one end marker")
    endix=lines.index(end)
    lines[endix:endix]=tranblock+[f"echo === END IN-SITU AC LINEARIZATION DIAGNOSTIC {stem} ==="]
    text="* Diagnostic derivative comparison only; not an acceptance PASS.\n"+"\n".join(lines)+"\n"
    path=OUT/f"{stem}.cir"
    path.write_text(text)
    return {"name":stem,"channel":channel,"amplitude_peak_v":float(amp),"input_node":input_node,
            "frozen_ldr_ohm":3417370.61,"oscillator":"disabled","deck":str(path.relative_to(ROOT))}

manifest=[generate(ch,label,amp) for ch in CHANNELS for label,amp in AMPLITUDES]
(OUT.parent/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(f"Generated {len(manifest)} in-situ AC linearization diagnostic decks; no acceptance threshold.")
