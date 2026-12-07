#!/usr/bin/env python3
"""Independent ideal-equation validation of CAB-FENDER full cascade R0.4.
Standard library only. 2,001 log points, 20 Hz–20 kHz.
No ngspice, finite-device, tolerance, noise, transient or hardware claim.
"""
import math

N = 2001
FREF = 1000.0
C_BP = 10e-9

TWIN_BRANCHES = (
    ("T1", 2000.0, 1.5, 5.93665257, 11800.0, 23700.0, 3400.0, 24300.0, +1),
    ("T2", 3000.0, 3.0, -4.94542200, 15800.0, 31600.0, 931.0, 34000.0, -1),
    ("T3", 4000.0, 2.5, 8.23942045, 9760.0, 20000.0, 866.0, 15000.0, +1),
    ("T4", 6000.0, 3.0, 3.80941145, 7870.0, 15800.0, 464.0, 38300.0, +1),
)
BASS_BRANCHES = (
    ("B1", 1500.0, 1.5, 5.39307883, 15800.0, 31600.0, 4530.0, 28000.0, +1),
    ("B2", 3000.0, 2.0, 7.57861827, 10700.0, 21000.0, 1500.0, 16900.0, +1),
    ("B3", 4200.0, 3.0, -6.68873243, 11300.0, 22600.0, 665.0, 23200.0, -1),
    ("B4", 5500.0, 3.0, 3.81156615, 8660.0, 17400.0, 511.0, 31600.0, +1),
)

def twin_target(f):
    s = 1j * 2 * math.pi * f
    wd = 2 * math.pi * 109.18
    w0 = 2 * math.pi * 113.0
    return (s / (s + wd)) * (s*s / (s*s + (w0/1.02)*s + w0*w0))

def bass_target(f):
    s = 1j * 2 * math.pi * f
    # Declared reference geometry: TAD K-CBM 4x10 baffle width = 533.4 mm.
    leff = 0.5334
    fc = 343.0 / (2 * math.pi * leff)
    w0 = 2 * math.pi * 97.0
    return (s / (s + 2*math.pi*fc)) * (s*s / (s*s + (w0/1.62)*s + w0*w0))

def sk_hp(f, r, c, k):
    s = 1j * 2 * math.pi * f
    w0 = 1.0 / (r*c)
    q = 1.0 / (3.0-k)
    x = s / w0
    return k*x*x / (x*x + x/q + 1.0)

def twin_lf(f):
    s = 1j * 2 * math.pi * f
    hp1 = s / (s + 1.0/(31e3*47e-9))
    hp2 = sk_hp(f, 64e3, 22e-9, 1.0+100e3/98e3)
    rsh = 1.0/(1.0/10e3 + 1.0/100e3)
    return hp1*hp2*rsh/(9.09e3+rsh)

def bass_lf(f):
    s = 1j * 2 * math.pi * f
    hp1 = s / (s + 1.0/(33.2e3*47e-9))
    hp2 = sk_hp(f, 75e3, 22e-9, 1.0+13.8e3/10e3)
    rsh = 1.0/(1.0/10e3 + 1.0/100e3)
    return hp1*hp2*rsh/(12.4e3+rsh)

def peq(f, f0, q, g):
    a = 10.0**(g/40.0)
    s = 1j*2*math.pi*f
    w = 2*math.pi*f0
    return (s*s+(a/q)*w*s+w*w)/(s*s+(1/q)*w*s+w*w)

def target_lp(f, fc, q):
    s = 1j*2*math.pi*f
    w = 2*math.pi*fc
    return w*w/(s*s+(w/q)*s+w*w)

def mfb_bp(f, r1, r2, r3):
    s = 1j*2*math.pi*f
    return -(r2*r3*C_BP*s)/(r1+r3+2*r1*r3*C_BP*s+r1*r2*r3*C_BP*C_BP*s*s)

def sk_lp(f, r, c, rg, rf):
    k = 1.0+rf/rg
    q = 1.0/(3.0-k)
    w = 1.0/(r*c)
    s = 1j*2*math.pi*f
    return k*w*w/(s*s+(w/q)*s+w*w)

def upper_target(f, branches, lp):
    h = 1.0+0j
    for _, f0, q, g, *_ in branches:
        h *= peq(f, f0, q, g)
    return h*target_lp(f, *lp)

def upper_circuit(f, branches, lp, rfb, rdry):
    h = rfb/rdry
    for _, _, _, _, r1, r2, r3, rs, sign in branches:
        am = r2/(2*r1)
        b = -mfb_bp(f, r1, r2, r3)/am
        h += sign*(rfb/rs)*am*b
    return h*sk_lp(f, *lp)

def evaluate(name, lf, branches, lp_target, lp_circuit, rfb, rdry,
             rms_limit, max_limit):
    def target(f):
        return (twin_target(f) if name == "TWIN" else bass_target(f))*upper_target(f, branches, lp_target)
    def circuit(f):
        return lf(f)*upper_circuit(f, branches, lp_circuit, rfb, rdry)
    tc, cc = target(FREF), circuit(FREF)
    errs = []
    for i in range(N):
        f = 20.0*(20000.0/20.0)**(i/(N-1))
        e = 20.0*math.log10(abs(circuit(f)/cc)/abs(target(f)/tc))
        errs.append((abs(e), e, f))
    rms = math.sqrt(sum(e*e for _,e,_ in errs)/N)
    mx, signed, fmx = max(errs, key=lambda x:x[0])
    gain = abs(lf(FREF))
    print(f"{name}: RMS={rms:.5f} dB; max={mx:.5f} dB at {fmx:.1f} Hz; LF absolute 1k={gain:.6f} V/V")
    if rms > rms_limit or mx > max_limit:
        raise SystemExit(f"FAIL {name}: full-cascade ideal-equation gate")

def main():
    twin_gain = abs(twin_lf(FREF))
    bass_gain = abs(bass_lf(FREF))
    print(f"LF passband gains: Twin={twin_gain:.6f}; Bassman={bass_gain:.6f}; mismatch={20*math.log10(bass_gain/twin_gain):+.4f} dB")
    evaluate("TWIN", twin_lf, TWIN_BRANCHES, (7134.99480,0.683152882),
             (2210.0,10e-9,10000.0,5360.0), 5982.0,10000.0,0.15,0.40)
    evaluate("BASSMAN", bass_lf, BASS_BRANCHES, (6032.50383,0.673256749),
             (2610.0,10e-9,10000.0,5110.0), 5620.0,10000.0,0.20,0.65)
    print("PASS: ideal-equation full-cascade gates only; SPICE/device/hardware tests remain separate.")

if __name__ == "__main__":
    main()
