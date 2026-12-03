#!/usr/bin/env python3
"""Generate 100 Hz and 10 kHz frozen-state in-situ AC/transient comparisons."""
from pathlib import Path
import json, sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/tube-ac-frequency-extension/decks"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
DATA=OUT.parent/"data"
DATA.mkdir(parents=True,exist_ok=True)

FREQUENCIES=(("100HZ",100,"10u"),("10KHZ",10000,"2u"))
manifest=[]

def replace_once(text,old,new,label):
    n=text.count(old)
    if n!=1: raise ValueError(f"{label}: expected one occurrence, found {n}: {old}")
    return text.replace(old,new,1)

def set_sine(text,source,amplitude,frequency,stem):
    lines=text.splitlines()
    ix=[i for i,line in enumerate(lines) if line.startswith(source+" ")]
    if len(ix)!=1 or "SIN(0 0.01 1000)" not in lines[ix[0]]:
        raise ValueError(f"{stem}: cannot set SIN source for {source}")
    lines[ix[0]]=lines[ix[0]].replace("SIN(0 0.01 1000)",f"SIN(0 {amplitude} {frequency})")
    return "\n".join(lines)+"\n"

for channel in ("NORMAL","VIBRATO"):
    base=(ROOT/f"tests/AB763_FULL_R0.7_{channel}_AC_DIAG_R0.2.cir").read_text()
    active="V_NORM_IN" if channel=="NORMAL" else "V_VIB_IN"
    inactive="V_VIB_IN" if channel=="NORMAL" else "V_NORM_IN"
    input_node="JN1" if channel=="NORMAL" else "JV1"
    for label,freq,tstep in FREQUENCIES:
        stem=f"AB763_FULL_R0.7_{channel}_INSITU_FREQ_{label}_0P5MV_R0.1"
        text=set_sine(base,active,"0.0005",freq,stem)
        text=set_sine(text,inactive,"0",freq,stem)
        text=replace_once(text,"V_VIBRATO_PEDAL VIB_PEDAL 0 DC 1","V_VIBRATO_PEDAL VIB_PEDAL 0 DC 0",stem+" oscillator control")
        text=replace_once(text,"R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1","R_VIBRATO_ENABLE_OPEN TFOOT 0 1G",stem+" fixed oscillator open")
        text=replace_once(text,"B_LDR INT_WIPER 0 I=V(INT_WIPER)/V(LDR_STATE)","R_LDR_FIXED INT_WIPER 0 3.41737061Meg",stem+" frozen LDR")
        lines=text.splitlines()
        ac_wr=[i for i,line in enumerate(lines) if line.startswith("wrdata ") and "vdb(OUT_HOT)" in line and "vp(OUT_HOT)" in line]
        if len(ac_wr)!=1: raise ValueError(f"{stem}: expected one AC wrdata command")
        lines[ac_wr[0]]=f"wrdata artifacts/tube-ac-frequency-extension/data/{stem}-ac.dat vdb(OUT_HOT) vp(OUT_HOT)"
        end=f"echo === END COMPLETE R0.7 {channel} AC DIAGNOSTIC ==="
        if lines.count(end)!=1: raise ValueError(f"{stem}: end marker missing")
        endix=lines.index(end)
        block=[
          f"meas ac AC_GAIN_TEST FIND vdb(OUT_HOT) AT={freq}",
          f"meas ac AC_PHASE_TEST FIND vp(OUT_HOT) AT={freq}",
          f"tran {tstep} 500m 0 {tstep}",
          "meas tran OUT_MAX MAX v(OUT_HOT) FROM=400m TO=500m",
          "meas tran OUT_MIN MIN v(OUT_HOT) FROM=400m TO=500m",
          f"meas tran IN_MAX MAX v({input_node}) FROM=400m TO=500m",
          f"meas tran IN_MIN MIN v({input_node}) FROM=400m TO=500m",
          f"wrdata artifacts/tube-ac-frequency-extension/data/{stem}-transient.dat v(OUT_HOT) v({input_node})",
          f"echo === END FREQ EXTENSION {stem} ==="
        ]
        lines[endix:endix]=block
        text="* Frozen-state frequency-extension diagnostic; no acceptance PASS is asserted.\n"+"\n".join(lines)+"\n"
        path=OUT/f"{stem}.cir"
        path.write_text(text)
        manifest.append({"name":stem,"channel":channel,"frequency_hz":freq,"input_node":input_node,
                         "amplitude_peak_v":0.0005,"max_step":tstep,"deck":str(path.relative_to(ROOT))})

(OUT.parent/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print("Generated four frozen-state 100 Hz / 10 kHz in-situ diagnostic decks.")
