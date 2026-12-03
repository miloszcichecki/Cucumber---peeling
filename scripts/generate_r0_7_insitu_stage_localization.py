#!/usr/bin/env python3
"""Generate R0.7 stage-localization decks for the full-connected AC mismatch."""
from pathlib import Path
import json, sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/tube-ac-stage-localization/decks"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
DATA=OUT.parent/"data"
DATA.mkdir(parents=True,exist_ok=True)

CHANNELS={
 "NORMAL":{
  "active":"V_NORM_IN","inactive":"V_VIB_IN","input":"JN1",
  "stages":[
   ("V1A_GRID","GN1"),("V1A_PLATE","PN1"),("V1A_PLATE_RDROP","D,PN1"),
   ("TREBLE_WIPER","NTRW"),("V1B_GRID","GN2"),("V1B_PLATE","PN2"),("V1B_PLATE_RDROP","D,PN2"),
   ("PI_HOT_PLATE","PPI_HOT"),("PI_COLD_PLATE","PPI_COLD"),("PI_DIFF","PPI_HOT,PPI_COLD"),
   ("PI_HOT_RDROP","C,PPI_HOT"),("PI_COLD_RDROP","C,PPI_COLD"),
   ("V7_PLATE_SENSE","P_HOT,P7"),("V9_PLATE_SENSE","P_COLD,P9"),
   ("OT_PRIMARY_DIFF","P_HOT,P_COLD"),("OUT_HOT","OUT_HOT")
  ]},
 "VIBRATO":{
  "active":"V_VIB_IN","inactive":"V_NORM_IN","input":"JV1",
  "stages":[
   ("V2A_GRID","GV1"),("V2A_PLATE","PV1"),("V2A_PLATE_RDROP","D,PV1"),
   ("TREBLE_WIPER","VTRW"),("V2B_GRID","GV2"),("V2B_PLATE","PV2"),("V2B_PLATE_RDROP","D,PV2"),
   ("V3A_PLATE","V3P"),("V4A_PLATE","V4AP"),("V4B_PLATE","V4BP"),
   ("PI_HOT_PLATE","PPI_HOT"),("PI_COLD_PLATE","PPI_COLD"),("PI_DIFF","PPI_HOT,PPI_COLD"),
   ("PI_HOT_RDROP","C,PPI_HOT"),("PI_COLD_RDROP","C,PPI_COLD"),
   ("V7_PLATE_SENSE","P_HOT,P7"),("V9_PLATE_SENSE","P_COLD,P9"),
   ("OT_PRIMARY_DIFF","P_HOT,P_COLD"),("OUT_HOT","OUT_HOT")
  ]}
}

def replace_once(text,old,new,label):
    n=text.count(old)
    if n!=1: raise ValueError(f"{label}: expected one occurrence, found {n}: {old}")
    return text.replace(old,new,1)

manifest=[]
for channel,meta in CHANNELS.items():
    text=(ROOT/f"tests/AB763_FULL_R0.7_{channel}_AC_DIAG_R0.2.cir").read_text()
    stem=f"AB763_FULL_R0.7_{channel}_INSITU_STAGE_LOCALIZATION_0P5MV_R0.1"
    for src,amp in ((meta["active"],"0.0005"),(meta["inactive"],"0")):
        lines=text.splitlines()
        ix=[i for i,line in enumerate(lines) if line.startswith(src+" ")]
        if len(ix)!=1 or "SIN(0 0.01 1000)" not in lines[ix[0]]:
            raise ValueError(f"{stem}: cannot set SIN amplitude for {src}")
        lines[ix[0]]=lines[ix[0]].replace("SIN(0 0.01 1000)",f"SIN(0 {amp} 1000)")
        text="\n".join(lines)+"\n"
    text=replace_once(text,"V_VIBRATO_PEDAL VIB_PEDAL 0 DC 1","V_VIBRATO_PEDAL VIB_PEDAL 0 DC 0",stem+" oscillator")
    text=replace_once(text,"R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1","R_VIBRATO_ENABLE_OPEN TFOOT 0 1G",stem+" fixed oscillator open")
    text=replace_once(text,"B_LDR INT_WIPER 0 I=V(INT_WIPER)/V(LDR_STATE)","R_LDR_FIXED INT_WIPER 0 3.41737061Meg",stem+" frozen LDR")
    lines=text.splitlines()
    ac_wr=[i for i,line in enumerate(lines) if line.startswith("wrdata ") and "vdb(OUT_HOT)" in line and "vp(OUT_HOT)" in line]
    if len(ac_wr)!=1: raise ValueError(f"{stem}: expected one AC wrdata command, found {len(ac_wr)}")
    lines[ac_wr[0]]=f"wrdata artifacts/tube-ac-stage-localization/data/{stem}-ac.dat vdb(OUT_HOT) vp(OUT_HOT)"
    ac_lines=[]
    tran_lines=[]
    for label,expr in meta["stages"]:
        ac_name=f"AC_{label}_1KHZ"
        tran_name=f"TR_{label}"
        if "," in expr:
            a,b=expr.split(",",1)
            vector=f"stage_{label.lower()}"
            dbvector=f"{vector}_db"
            ac_lines += [f"let {vector} = v({a})-v({b})",
                         f"let {dbvector} = 20*log10(mag({vector}))",
                         f"meas ac {ac_name} FIND {dbvector} AT=1k"]
            tvector=f"tran_stage_{label.lower()}"
            tran_lines += [
                f"let {tvector} = v({a})-v({b})",
                f"meas tran {tran_name}_MAX MAX {tvector} FROM=400m TO=500m",
                f"meas tran {tran_name}_MIN MIN {tvector} FROM=400m TO=500m"
            ]
        else:
            ac_lines.append(f"meas ac {ac_name} FIND vdb({expr}) AT=1k")
            tran_lines += [
                f"meas tran {tran_name}_MAX MAX v({expr}) FROM=400m TO=500m",
                f"meas tran {tran_name}_MIN MIN v({expr}) FROM=400m TO=500m"
            ]
    end=f"echo === END COMPLETE R0.7 {channel} AC DIAGNOSTIC ==="
    if lines.count(end)!=1: raise ValueError(f"{stem}: end marker missing")
    endix=lines.index(end)
    lines[endix:endix]=ac_lines
    endix=lines.index(end)
    tran=[
      "tran 10u 500m 0 10u",*tran_lines,
      f"meas tran IN_MAX MAX v({meta['input']}) FROM=400m TO=500m",
      f"meas tran IN_MIN MIN v({meta['input']}) FROM=400m TO=500m",
      "print IN_MAX IN_MIN",
      f"wrdata artifacts/tube-ac-stage-localization/data/{stem}.dat v(OUT_HOT) v({meta['input']})"
    ]
    lines[endix:endix]=tran+[f"echo === END STAGE LOCALIZATION {stem} ==="]
    text="* Stage localization diagnostic only; no tube-linearization PASS is asserted.\n"+"\n".join(lines)+"\n"
    path=OUT/f"{stem}.cir"
    path.write_text(text)
    manifest.append({"name":stem,"channel":channel,"input_node":meta["input"],"amplitude_peak_v":0.0005,
                     "stages":[x[0] for x in meta["stages"]],"deck":str(path.relative_to(ROOT))})

(OUT.parent/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print("Generated two full-connected stage-localization decks; diagnostic only.")
