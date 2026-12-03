#!/usr/bin/env python3
"""Generate full-connected R0.7 VIBRATO stage-boundary complex transfer sweep (metric parser correction)."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-vibrato-block-transfer"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
src=ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
s=src.read_text()
old="ac dec 30 10 100k"
if s.count(old)!=1: raise ValueError("Expected one canonical AC sweep line")
s=s.replace(old,"ac dec 60 1 1meg",1)

blocks=[
 ("JACK_TO_GRID","v(GV1)/v(JV1)"),
 ("V1A","v(PV1)/v(GV1)"),
 ("TONE_STACK","v(VTRW)/v(PV1)"),
 ("V1B","v(PV2)/v(VTRW)"),
 ("VIBRATO_DRY_COUPLING","v(VIB_DRY)/v(PV2)"),
 ("MIX_AND_INTENSITY","v(MIX)/v(VIB_DRY)"),
 ("PI_HOT","v(PPI_HOT)/v(MIX)"),
 ("PI_COLD","v(PPI_COLD)/v(MIX)"),
 ("OUTPUT_HOT_HALF","v(P_HOT)/v(PPI_HOT)"),
 ("OUTPUT_COLD_HALF","v(P_COLD)/v(PPI_COLD)"),
 ("OUTPUT_TRANSFORMER","v(OUT_HOT)/(v(P_HOT)-v(P_COLD))"),
 ("COMPLETE_AUDIO_PATH","v(OUT_HOT)/v(JV1)"),
]
lines=["echo === R0.7 VIBRATO BLOCK-BOUNDARY COMPLEX TRANSFER ==="]
for name,expr in blocks:
 lines += [f"let H_{name} = {expr}",f"let MAG_{name} = mag(H_{name})",f"let PH_{name} = vp(H_{name})"]
 for freq,label in ((100,"100HZ"),(1000,"1KHZ"),(10000,"10KHZ")):
  lines.append(f"meas ac MAG_{name}_{label} FIND MAG_{name} AT={freq}")
  lines.append(f"meas ac PH_{name}_{label} FIND PH_{name} AT={freq}")
lines += ["set wr_singlescale","set wr_vecnames"]
vecs=[]
for name,_ in blocks:
 vecs += [f"MAG_{name}",f"PH_{name}"]
lines.append("wrdata artifacts/r0.7-vibrato-block-transfer/data/AB763_R0.7_VIBRATO_BLOCK_TRANSFER.dat "+" ".join(vecs))
anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
if s.count(anchor)!=1: raise ValueError("AC measurement anchor not unique")
s=s.replace(anchor,"\n".join(lines)+"\n"+anchor,1)
oldwr="wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)"
if s.count(oldwr)!=1: raise ValueError("Original wrdata line not unique")
s=s.replace(oldwr,"* Original single-output export superseded by block-transfer matrix export",1)
(OUT/"AB763_R0.7_VIBRATO_BLOCK_TRANSFER_R0.1.cir").write_text("* Diagnostic derivative only; canonical reference unchanged.\n"+s)
print("Generated full-connected VIBRATO block transfer deck")
