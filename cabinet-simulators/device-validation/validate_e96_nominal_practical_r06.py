#!/usr/bin/env python3
"""Candidate E96 nominal substitutions plus 1% resistors / 5% capacitors for R0.6."""
import math
import numpy as np

N=2001
SAMPLES=512
SEED=20261207
F=np.geomspace(20.0,20000.0,N)
S=1j*2.0*np.pi*F[None,:]

TWIN_TARGET_BRANCHES=((2000.0,1.5,5.93665257),(3000.0,3.0,-4.94542200),(4000.0,2.5,8.23942045),(6000.0,3.0,3.80941145))
BASS_TARGET_BRANCHES=((1500.0,1.5,5.39307883),(3000.0,2.0,7.57861827),(4200.0,3.0,-6.68873243),(5500.0,3.0,3.81156615))

def twin_target(f):
    s=1j*2*np.pi*np.asarray(f); wd=2*np.pi*109.18; w0=2*np.pi*113.0
    return (s/(s+wd))*(s*s/(s*s+(w0/1.02)*s+w0*w0))

def bass_target(f):
    s=1j*2*np.pi*np.asarray(f); fc=343.0/(2*np.pi*.5334); w0=2*np.pi*97.0
    return (s/(s+2*np.pi*fc))*(s*s/(s*s+(w0/1.62)*s+w0*w0))

def peq(f,f0,q,g):
    s=1j*2*np.pi*np.asarray(f); a=10.0**(g/40.0); w=2*np.pi*f0
    return (s*s+(a/q)*w*s+w*w)/(s*s+(1.0/q)*w*s+w*w)

def target_lp(f,fc,q):
    s=1j*2*np.pi*np.asarray(f); w=2*np.pi*fc
    return w*w/(s*s+(w/q)*s+w*w)

def upper_target(f,branches,lp):
    h=np.ones_like(np.asarray(f),dtype=complex)
    for f0,q,g in branches: h*=peq(f,f0,q,g)
    return h*target_lp(f,*lp)

def sk_hp(f,r1,r2,c1,c2,k):
    s=1j*2*np.pi*np.asarray(f)
    den=1.0+s*(r1*c1+r1*c2+(1.0-k)*r2*c2)+s*s*r1*r2*c1*c2
    return k*s*s*r1*r2*c1*c2/den

def sk_lp(f,r1,r2,c1,c2,rg,rf):
    s=1j*2*np.pi*np.asarray(f); k=1.0+rf/rg
    den=1.0+s*(r2*c2+r1*c2+(1.0-k)*r1*c1)+s*s*r1*r2*c1*c2
    return k/den

def hp1(f,r,c):
    s=1j*2*np.pi*np.asarray(f)
    return s/(s+1.0/(r*c))

def divider(rs,rsh,rload):
    rp=1.0/(1.0/rsh+1.0/rload)
    return rp/(rs+rp)

def mfb(f,rin,rfb,rg,c_out,c_inv):
    s=1j*2*np.pi*np.asarray(f)
    return -(rfb*rg*c_inv*s)/(rin+rg+rin*rg*(c_out+c_inv)*s+rin*rg*rfb*c_out*c_inv*s*s)

def upper_circuit(f,p,which):
    if which=="TW":
        inv=-p["R_TW_INV_FB"]/p["R_TW_INV_IN"]
        rfb=p["R_TW_SUM_FB"]; rdry=p["R_TW_DRY"]
        branches=(("T1",False),("T2",True),("T3",False),("T4",False))
        nodes=0.0
        for name,negative in branches:
            hm=mfb(f,p[f"R_{name}_IN"],p[f"R_{name}_FB"],p[f"R_{name}_GND"],p[f"C_{name}_OUT"],p[f"C_{name}_INV"])
            nodes+=hm*(inv if negative else 1.0)/p[f"R_{name}_SUM"]
        summer=-rfb*(inv/rdry+nodes)
        lp=sk_lp(f,p["R_TW_LP1"],p["R_TW_LP2"],p["C_TW_LP1"],p["C_TW_LP2"],p["R_TW_LP_G"],p["R_TW_LP_F"])
        return summer*lp
    inv=-p["R_B_INV_FB"]/p["R_B_INV_IN"]
    rfb=p["R_B_SUM_FB"]; rdry=p["R_B_DRY"]
    branches=(("B1",False),("B2",False),("B3",True),("B4",False))
    nodes=0.0
    for name,negative in branches:
        hm=mfb(f,p[f"R_{name}_IN"],p[f"R_{name}_FB"],p[f"R_{name}_GND"],p[f"C_{name}_OUT"],p[f"C_{name}_INV"])
        nodes+=hm*(inv if negative else 1.0)/p[f"R_{name}_SUM"]
    summer=-rfb*(inv/rdry+nodes)
    lp=sk_lp(f,p["R_B_LP1"],p["R_B_LP2"],p["C_B_LP1"],p["C_B_LP2"],p["R_B_LP_G"],p["R_B_LP_F"])
    return summer*lp

def circuit(f,p,which):
    if which=="TW":
        lf=hp1(f,p["R_TW_DIPOLE"],p["C_TW_DIPOLE"])*sk_hp(f,p["R_TW_HP2_1"],p["R_TW_HP2_2"],p["C_TW_HP2_1"],p["C_TW_HP2_2"],1.0+p["R_TW_FB"]/p["R_TW_GND"])*divider(p["R_TW_ATTEN_SER"],p["R_TW_ATTEN_SHUNT"],p["R_TW_LOAD"])
        return lf*upper_circuit(f,p,"TW")*p["R_TW_FINAL_LOAD"]/(p["R_TW_FINAL_LOAD"]+p["R_TW_OUT"])
    lf=hp1(f,p["R_BASS_DIP"],p["C_BASS_DIP"])*sk_hp(f,p["R_BASS_HP2_1"],p["R_BASS_HP2_2"],p["C_BASS_HP2_1"],p["C_BASS_HP2_2"],1.0+p["R_BASS_HP2_FB"]/p["R_BASS_HP2_GND"])*divider(p["R_BASS_ATTEN_SER"],p["R_BASS_ATTEN_SHUNT"],p["R_BASS_LF_LOAD"])
    return lf*upper_circuit(f,p,"BA")*p["R_B_FINAL_LOAD"]/(p["R_B_FINAL_LOAD"]+p["R_B_OUT"])

P={
"R_TW_DIPOLE":31e3,"R_TW_HP2_1":63.4e3,"R_TW_HP2_2":63.4e3,"R_TW_FB":100e3,"R_TW_GND":97.6e3,
"R_TW_ATTEN_SER":9.09e3,"R_TW_ATTEN_SHUNT":10e3,"R_TW_LOAD":100e3,"R_TW_INV_IN":10e3,"R_TW_INV_FB":10e3,"R_TW_DRY":10e3,"R_TW_SUM_FB":6.19e3,
"R_TW_LP1":2.21e3,"R_TW_LP2":2.21e3,"R_TW_LP_G":10.5e3,"R_TW_LP_F":5.11e3,"R_TW_FINAL_LOAD":100e3,
"R_BASS_DIP":33.2e3,"R_BASS_HP2_1":75e3,"R_BASS_HP2_2":75e3,"R_BASS_HP2_FB":13.7e3,"R_BASS_HP2_GND":10e3,
"R_BASS_ATTEN_SER":12.4e3,"R_BASS_ATTEN_SHUNT":10e3,"R_BASS_LF_LOAD":100e3,"R_B_LOAD":100e3,"R_B_INV_IN":10e3,"R_B_INV_FB":10e3,"R_B_DRY":10e3,"R_B_SUM_FB":5.62e3,
"R_B_LP1":2.61e3,"R_B_LP2":2.61e3,"R_B_LP_G":10e3,"R_B_LP_F":5.11e3,"R_B_FINAL_LOAD":100e3,
"C_TW_DIPOLE":47e-9,"C_TW_HP2_1":22e-9,"C_TW_HP2_2":22e-9,"C_TW_LP1":10e-9,"C_TW_LP2":10e-9,
"C_BASS_DIP":47e-9,"C_BASS_HP2_1":22e-9,"C_BASS_HP2_2":22e-9,"C_B_LP1":10e-9,"C_B_LP2":10e-9,
}
branches={
"T1":(11.8e3,24.9e3,3.09e3,24.9e3),"T2":(16.2e3,34.0e3,825.0,35.7e3),
"T3":(9.53e3,18.7e3,909.0,14.3e3),"T4":(7.87e3,16.9e3,464.0,38.3e3),
"B1":(15.0e3,30.9e3,4.42e3,26.7e3),"B2":(11.0e3,19.6e3,1.74e3,15.0e3),
"B3":(11.5e3,21.0e3,768.0,20.5e3),"B4":(8.66e3,16.5e3,549.0,31.6e3)
}
for name,(rin,rfb,rg,rs) in branches.items():
    P[f"R_{name}_IN"]=rin; P[f"R_{name}_FB"]=rfb; P[f"R_{name}_GND"]=rg; P[f"R_{name}_SUM"]=rs
    P[f"C_{name}_OUT"]=10e-9; P[f"C_{name}_INV"]=10e-9
P["R_TW_OUT"]=680.0
P["R_B_OUT"]=680.0

PRECISION_R={
"R_TW_SUM_FB","R_TW_DRY","R_TW_INV_IN","R_TW_INV_FB","R_B_SUM_FB","R_B_DRY","R_B_INV_IN","R_B_INV_FB",
"R_TW_FB","R_TW_GND","R_BASS_HP2_FB","R_BASS_HP2_GND","R_TW_LP_G","R_TW_LP_F","R_B_LP_G","R_B_LP_F",
"R_TW_ATTEN_SER","R_TW_ATTEN_SHUNT","R_BASS_ATTEN_SER","R_BASS_ATTEN_SHUNT",
"R_TW_HP2_1","R_TW_HP2_2","R_BASS_HP2_1","R_BASS_HP2_2","R_TW_LP1","R_TW_LP2","R_B_LP1","R_B_LP2"
}
MFB_R={f"R_{n}_{k}" for n in ("T1","T2","T3","T4","B1","B2","B3","B4") for k in ("IN","FB","GND")}
TIGHT_C={
"C_TW_DIPOLE","C_TW_HP2_1","C_TW_HP2_2","C_TW_LP1","C_TW_LP2","C_BASS_DIP","C_BASS_HP2_1","C_BASS_HP2_2","C_B_LP1","C_B_LP2",
"C_B1_INV","C_B3_INV","C_T1_INV","C_T3_OUT","C_T3_INV","C_T2_OUT","C_T2_INV","C_B3_OUT","C_B4_INV","C_B2_OUT","C_T1_OUT","C_T4_INV","C_T4_OUT"
}
MEDIUM_C={f"C_{n}_{side}" for n in ("T1","T2","T3","T4","B1","B2","B3","B4") for side in ("OUT","INV")}

def main():
    rng=np.random.default_rng(SEED)
    sample={}; counts={"R_1%":0,"C_5%":0,"FIXED_LOAD":0}
    for name,value in P.items():
        if name in ("R_TW_FINAL_LOAD","R_B_FINAL_LOAD"):
            tol=0.0
            counts["FIXED_LOAD"]+=1
        elif name.startswith("R_"):
            tol=.01
            counts["R_1%"]+=1
        else:
            tol=.05
            counts["C_5%"]+=1
        sample[name]=value*(1.0+rng.uniform(-tol,tol,(SAMPLES,1)))

    def analyse(which):
        h=circuit(F,sample,which)
        href=circuit(np.array([1000.0]),sample,which)[:,0]
        if which=="TW":
            t=twin_target(F)*upper_target(F,TWIN_TARGET_BRANCHES,(7134.99480,.683152882))
            tr=(twin_target(np.array([1000.0]))*upper_target(np.array([1000.0]),TWIN_TARGET_BRANCHES,(7134.99480,.683152882)))[0]
            nominal=abs(circuit(np.array([1000.0]),P,which)[0])
        else:
            t=bass_target(F)*upper_target(F,BASS_TARGET_BRANCHES,(6032.50383,.673256749))
            tr=(bass_target(np.array([1000.0]))*upper_target(np.array([1000.0]),BASS_TARGET_BRANCHES,(6032.50383,.673256749)))[0]
            nominal=abs(circuit(np.array([1000.0]),P,which)[0])
        err=20.0*np.log10(np.abs(h/href[:,None])/np.abs(t[None,:]/tr))
        rms=np.sqrt(np.mean(err*err,axis=1))
        maxabs=np.max(np.abs(err),axis=1)
        wi=np.argmax(np.abs(err),axis=1)
        gain_db=20.0*np.log10(np.abs(href)/nominal)
        return rms,maxabs,wi,gain_db,np.abs(href)

    tw=analyse("TW"); ba=analyse("BA")
    def report(label,result):
        rms,mx,wi,gdb,_=result
        worst=int(np.argmax(mx))
        print(f"{label}: RMS p50/p95/p99/max = {np.percentile(rms,50):.4f}/{np.percentile(rms,95):.4f}/{np.percentile(rms,99):.4f}/{np.max(rms):.4f} dB")
        print(f"{label}: max|error| p50/p95/p99/max = {np.percentile(mx,50):.4f}/{np.percentile(mx,95):.4f}/{np.percentile(mx,99):.4f}/{np.max(mx):.4f} dB")
        print(f"{label}: 1 kHz gain deviation min/p95/max = {np.min(gdb):+.4f}/{np.percentile(gdb,95):+.4f}/{np.max(gdb):+.4f} dB")
        print(f"{label}: worst sample #{worst+1} at {F[wi[worst]]:.1f} Hz; RMS={rms[worst]:.4f} dB; max={mx[worst]:.4f} dB")
    report("TWIN",tw); report("BASSMAN",ba)
    mismatch=20.0*np.log10(ba[4]/tw[4])
    print(f"Inter-channel 1 kHz mismatch: p95={np.percentile(mismatch,95):+.4f} dB; p99={np.percentile(mismatch,99):+.4f} dB; range={np.min(mismatch):+.4f}..{np.max(mismatch):+.4f} dB")
    print("Tolerance map counts: "+", ".join(f"{k}={v}" for k,v in counts.items()))
    twpass=np.mean((tw[0]<=.75)&(tw[1]<=1.50))
    bpass=np.mean((ba[0]<=.75)&(ba[1]<=1.55))
    mismatch=20.0*np.log10(ba[4]/tw[4])
    mismatch_max=max(abs(np.min(mismatch)),abs(np.max(mismatch)))
    print("E96 nominal substitutions: Twin HP2 63.4k/63.4k, feedback ground 97.6k; Bassman HP2 gain resistor 13.7k; T4 FB 16.9k; B2 IN/FB 11.0k/19.6k; B3 FB 21.0k; Bassman summer FB 5.62k; Bassman LP1 2.61k.")\n    print("Practical gates: Twin RMS<=0.75 dB / max<=1.50 dB; Bassman RMS<=0.75 dB / max<=1.55 dB")
    print(f"Samples meeting practical gates: Twin={twpass*100:.2f}%; Bassman={bpass*100:.2f}%")
    print(f"Maximum absolute inter-channel 1 kHz mismatch in sample set: {mismatch_max:.4f} dB")
    if twpass<1.0 or bpass<1.0 or mismatch_max>.60:
        raise SystemExit("FAIL: practical 1% resistor / 5% capacitor tolerance screen")
    print(f"PASS: E96-rounded R0.6 candidate practical-grade screen; {SAMPLES} independent samples; seed={SEED}; 2,001 points per cabinet.")
    print("LIMIT: independent uniform tolerances; ideal-opamp response screen, not exhaustive simultaneous corners, correlated lots, temperature, aging or hardware yield.")

if __name__=="__main__": main()
