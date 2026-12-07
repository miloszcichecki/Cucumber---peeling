#!/usr/bin/env python3
"""Coordinate-descent search over adjacent E96 values for R0.6 procurement candidates."""
import numpy as np
import validate_practical_tolerance_r06 as m

F=np.geomspace(20.0,20000.0,2001)
def response(which):
    h=m.circuit(F,m.P,which)
    href=m.circuit(np.array([1000.0]),m.P,which)[0]
    if which=="TW":
        target=m.twin_target(F)*m.upper_target(F,m.TWIN_TARGET_BRANCHES,(7134.99480,.683152882))
        tr=(m.twin_target(np.array([1000.0]))*m.upper_target(np.array([1000.0]),m.TWIN_TARGET_BRANCHES,(7134.99480,.683152882)))[0]
    else:
        target=m.bass_target(F)*m.upper_target(F,m.BASS_TARGET_BRANCHES,(6032.50383,.673256749))
        tr=(m.bass_target(np.array([1000.0]))*m.upper_target(np.array([1000.0]),m.BASS_TARGET_BRANCHES,(6032.50383,.673256749)))[0]
    err=20*np.log10(np.abs(h/href)/np.abs(target/tr))
    rms=float(np.sqrt(np.mean(err*err)))
    mx=float(np.max(np.abs(err)))
    fmax=float(F[np.argmax(np.abs(err))])
    return rms,mx,fmax

def score(which):
    rms,mx,_=response(which)
    return rms+0.25*mx

# Candidate variables: (label, channel, kind, key, index, available E96 values)
vars=[
 ("Twin HP2 R1=R2","TW","P",("R_TW_HP2_1","R_TW_HP2_2"),None,[63.4e3,64.9e3]),
 ("Twin HP2 feedback-ground R","TW","P",("R_TW_GND",),None,[97.6e3,100e3]),
 ("Twin T4 feedback R","TW","B",("T4",),1,[16.9e3,17.4e3]),
 ("Bassman HP2 gain R","BA","P",("R_BASS_HP2_FB",),None,[13.7e3,14.0e3]),
 ("Bassman B2 input R","BA","B",("B2",),0,[10.7e3,11.0e3]),
 ("Bassman B2 feedback R","BA","B",("B2",),1,[19.6e3,20.0e3]),
 ("Bassman B3 feedback R","BA","B",("B3",),1,[20.5e3,21.0e3]),
 ("Bassman summer feedback R","BA","P",("R_B_SUM_FB",),None,[5.49e3,5.62e3]),
 ("Bassman LP1 R","BA","P",("R_B_LP1",),None,[2.61e3,2.67e3]),
]
# Start from nearest-value candidate.
for label,ch,kind,key,index,opts in vars:
    if kind=="P":
        for k in key: m.P[k]=opts[0]
    else:
        b=list(m.branches[key[0]]); b[index]=opts[0]; m.branches[key[0]]=tuple(b)

print("Starting nearest-E96 fit:")
for ch in ("TW","BA"):
    print(f"  {ch}: RMS={response(ch)[0]:.4f} dB; max={response(ch)[1]:.4f} dB at {response(ch)[2]:.1f} Hz")

for iteration in range(4):
    changed=0
    for label,ch,kind,key,index,opts in vars:
        best=None
        current=None
        for value in opts:
            if kind=="P":
                old=[m.P[k] for k in key]
                for k in key: m.P[k]=value
            else:
                old=list(m.branches[key[0]])
                b=list(old); b[index]=value; m.branches[key[0]]=tuple(b)
            s=score(ch)
            if best is None or s<best[0]: best=(s,value)
            if kind=="P":
                for k,v in zip(key,old): m.P[k]=v
            else:
                m.branches[key[0]]=tuple(old)
        chosen=best[1]
        if kind=="P":
            old=m.P[key[0]]
            for k in key: m.P[k]=chosen
        else:
            b=list(m.branches[key[0]]); b[index]=chosen; m.branches[key[0]]=tuple(b)
        if abs(chosen-(old if kind=="P" else old[index]))>1e-9: changed+=1
    print(f"Coordinate pass {iteration+1}: {changed} values changed")

print("Optimized E96 nominal values:")
for label,ch,kind,key,index,opts in vars:
    value=m.P[key[0]] if kind=="P" else m.branches[key[0]][index]
    print(f"  {label}: {value/1000:.3f} kOhm")
for ch in ("TW","BA"):
    rms,mx,fmax=response(ch)
    print(f"FINAL {ch}: RMS={rms:.4f} dB; max={mx:.4f} dB at {fmax:.1f} Hz")
