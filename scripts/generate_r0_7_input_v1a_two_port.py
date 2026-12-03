#!/usr/bin/env python3
"""Generate paired full-connected R0.7 VIBRATO input-network and V2A port fixtures."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-input-v1a-two-port"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
base=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()

def once(s,old,new,label):
    n=s.count(old)
    if n!=1: raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)

def sweep(kind,node):
    z=f"Z_{kind}"
    lines=[f"let {z}=v({node})",f"let {z}_REAL=real({z})",f"let {z}_IMAG=imag({z})",
           f"let {z}_MAG=mag({z})",f"let {z}_PHASE=vp({z})"]
    for f,l in ((100,"100HZ"),(1000,"1KHZ"),(10000,"10KHZ")):
        for field in ("REAL","IMAG","MAG","PHASE"):
            lines.append(f"meas ac {z}_{field}_{l} FIND {z}_{field} AT={f}")
    lines += ["set wr_singlescale","set wr_vecnames",
              f"wrdata artifacts/r0.7-input-v1a-two-port/data/AB763_R0.7_{kind}.dat {z}_REAL {z}_IMAG {z}_MAG {z}_PHASE"]
    return "\n".join(lines)

def h_export(name,expr):
    return "\n".join([f"let {name}={expr}",f"let {name}_REAL=real({name})",
      f"let {name}_IMAG=imag({name})",f"let {name}_MAG=mag({name})",f"let {name}_PHASE=vp({name})",
      "set wr_singlescale","set wr_vecnames",
      f"wrdata artifacts/r0.7-input-v1a-two-port/data/AB763_R0.7_{name}.dat {name}_REAL {name}_IMAG {name}_MAG {name}_PHASE"])

def finish(s,extra,label,keep_output_measurements=False):
    s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg",label+" sweep")
    anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    # Output-stage measurements are valid only for the H(f) fixtures. In Zin/Zout
    # fixtures a downstream stage is deliberately isolated, so OUT_HOT may be
    # unexcited or outside the measured response range; do not let unrelated
    # full-amplifier probes invalidate a local two-port measurement.
    if keep_output_measurements:
        s=once(s,anchor,extra+"\n"+anchor,label+" measurements")
    else:
        s=once(s,anchor,extra,label+" measurements")
        for line in (
            "meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n",
            "meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n",
            "meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n",
            "meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n",
            "print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n",
        ):
            s=s.replace(line,"")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
           "* Original full-path export omitted in paired-port derivative.",label+" export")
    return s

def b00_zin():
    s=once(base,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero guitar source")
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
           "I_ZIN 0 JV1 DC 0 AC 1","inject at jack tip")
    return finish(s,sweep("B00_ZIN","JV1"),"B00 Zin")

def b00_zout():
    s=once(base,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero guitar source")
    s=once(s,"X_V2A PV1 GV1 KV1 12AX7",
           "* B00 ZOUT: disconnect V2A grid load from input-network output.","disconnect V2A load")
    s=once(s,"R_VIB_68K_2 JV2 GV1 68k",
           "R_VIB_68K_2 JV2 GV1 68k\nR_B00_ZOUT_DCREF GV1 0 1G\nI_B00_ZOUT 0 GV1 DC 0 AC 1",
           "inject at input-network output")
    return finish(s,sweep("B00_ZOUT","GV1"),"B00 Zout")

def b00_h():
    return finish(base,h_export("H_B00","v(GV1)/v(JV1)"),"B00 H",keep_output_measurements=True)

def b01_zin():
    s=once(base,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero guitar source")
    s=once(s,"R_VIB_68K_1 JV1 GV1 68k","* B01 ZIN: isolate V2A grid port from input network.","disconnect input network 68k-1")
    s=once(s,"R_VIB_68K_2 JV2 GV1 68k","* B01 ZIN: disconnect second input branch.","disconnect input network 68k-2")
    s=once(s,"R_VIB_1M JV1 0 1meg","R_VIB_1M JV1 0 1meg\nR_B01_ZIN_DCREF GV1 0 1G\nI_B01_ZIN 0 GV1 DC 0 AC 1",
           "inject at V2A grid")
    return finish(s,sweep("B01_ZIN","GV1"),"B01 Zin")

def b01_zout():
    s=once(base,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero guitar source")
    s=once(s,"C_VIB_TONE_IN PV1 VTONE_IN 0.047u",
           "C_VIB_TONE_IN PV1 VTONE_IN 0.047u\n* B01 ZOUT: tone-stack input is disconnected.\nR_B01_ZOUT_DCREF PV1 0 1G\nI_B01_ZOUT 0 PV1 DC 0 AC 1",
           "inject at V2A plate")
    return finish(s,sweep("B01_ZOUT","PV1"),"B01 Zout")

def b01_h():
    return finish(base,h_export("H_B01","v(PV1)/v(GV1)"),"B01 H",keep_output_measurements=True)

def b00_b01_connected_h():
    return finish(base,h_export("H_B00_B01","v(PV1)/v(JV1)"),"B00 to B01 connected H",keep_output_measurements=True)

decks=[
("AB763_R0.7_B00_ZIN_R0.1.cir",b00_zin),
("AB763_R0.7_B00_ZOUT_R0.1.cir",b00_zout),
("AB763_R0.7_B00_H_R0.1.cir",b00_h),
("AB763_R0.7_B01_ZIN_R0.1.cir",b01_zin),
("AB763_R0.7_B01_ZOUT_R0.1.cir",b01_zout),
("AB763_R0.7_B01_H_R0.1.cir",b01_h),
("AB763_R0.7_B00_B01_CONNECTED_H_R0.1.cir",b00_b01_connected_h),
]
for name,fn in decks:
    p=OUT/name
    p.write_text("* Paired B00/B01 diagnostic derivative; canonical R0.7 sources remain unchanged.\n"+fn())
    print(p)
