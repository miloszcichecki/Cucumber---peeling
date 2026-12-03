#!/usr/bin/env python3
"""Post-process ngspice Middlebrook voltage-injection data for AB763.

Middlebrook Eq. 18:
    T_v = (1 + r) T + r, r = Z2/Z1
    T   = (T_v - r)/(1 + r)
Phases in ngspice wrdata files are radians.
"""
import cmath
import math
import sys


def rows(path):
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            out.append([float(x) for x in s.split()])
    return out


def unwrap(phases):
    result = []
    offset = 0.0
    prev = phases[0]
    result.append(prev)
    for p in phases[1:]:
        d = p - prev
        if d > math.pi:
            offset -= 2 * math.pi
        elif d < -math.pi:
            offset += 2 * math.pi
        result.append(p + offset)
        prev = p
    return result


def crossings(freq, mag, phase):
    p = unwrap(phase)
    unity = []
    for i in range(len(freq) - 1):
        if (mag[i] - 1.0) * (mag[i + 1] - 1.0) < 0:
            q = (1.0 - mag[i]) / (mag[i + 1] - mag[i])
            fc = 10 ** (math.log10(freq[i]) + q * (math.log10(freq[i + 1]) - math.log10(freq[i])))
            pc = p[i] + q * (p[i + 1] - p[i])
            wrapped = (math.degrees(pc) + 180.0) % 360.0 - 180.0
            unity.append((fc, wrapped, 180.0 - abs(wrapped)))
    phase_cross = []
    lo, hi = min(p), max(p)
    k0 = math.floor((lo - math.pi) / (2 * math.pi)) - 1
    k1 = math.ceil((hi - math.pi) / (2 * math.pi)) + 1
    for level in (math.pi + 2 * math.pi * k for k in range(k0, k1 + 1)):
        for i in range(len(freq) - 1):
            if (p[i] - level) * (p[i + 1] - level) < 0:
                q = (level - p[i]) / (p[i + 1] - p[i])
                fc = 10 ** (math.log10(freq[i]) + q * (math.log10(freq[i + 1]) - math.log10(freq[i])))
                lm = math.log10(mag[i]) + q * (math.log10(mag[i + 1]) - math.log10(mag[i]))
                phase_cross.append((fc, -20.0 * lm))
    return unity, phase_cross


def analyze(tag, magphase_path, z_path):
    tv_rows = rows(magphase_path)
    z_rows = rows(z_path)
    if len(tv_rows) != len(z_rows):
        raise ValueError(f"{tag}: frequency grid length mismatch")
    freq, mag, phase = [], [], []
    for tv, zr in zip(tv_rows, z_rows):
        f = tv[0]
        if abs(f - zr[0]) > max(1e-9, f * 1e-8):
            raise ValueError(f"{tag}: frequency mismatch")
        tv_complex = cmath.rect(tv[4], tv[6])
        r_complex = cmath.rect(zr[8], zr[10])
        t_true = (tv_complex - r_complex) / (1.0 + r_complex)
        freq.append(f)
        mag.append(abs(t_true))
        phase.append(cmath.phase(t_true))
    unity, phase_cross = crossings(freq, mag, phase)
    if not unity or not phase_cross:
        raise ValueError(f"{tag}: no unity/phase crossings found")
    min_pm = min(x[2] for x in unity)
    min_gm = min(x[1] for x in phase_cross)
    print(tag)
    for fc, ph, pm in unity:
        print(f"  unity {fc:.3f} Hz: phase={ph:.2f} deg, PM={pm:.2f} deg")
    for fc, gm in phase_cross:
        print(f"  -180deg crossing {fc:.3f} Hz: GM={gm:.2f} dB")
    print(f"  MIN PM={min_pm:.2f} deg, MIN GM={min_gm:.2f} dB")
    return min_pm, min_gm


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("usage: analyze_nfb_middlebrook_r1.py <stable-magphase.dat> <wrong-dot-magphase.dat> <z-injection.dat>")
    stable = analyze("NFB-stable secondary polarity", sys.argv[1], sys.argv[3])
    wrong = analyze("Wrong-dot control", sys.argv[2], sys.argv[3])
    if stable[0] < 45.0 or stable[1] <= 0.0:
        raise SystemExit("FAIL: NFB-stable candidate does not meet minimum PM/GM gate")
    if wrong[1] >= 0.0:
        raise SystemExit("FAIL: wrong-dot control did not expose negative gain margin")
    print("PASS: corrected Middlebrook analysis agrees with transient polarity controls")
