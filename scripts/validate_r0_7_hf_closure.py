#!/usr/bin/env python3
"""Reconstruct the full-connected R0.7 VIBRATO H(f) from measured block boundaries."""
import cmath, csv, json, math
from pathlib import Path

# (magnitude V/V, phase radians), transcribed from the committed R0.1 matrix report.
DATA = {
 100: [(0.49996,-0.00183),(48.415,3.09752),(0.12661,0.03045),(5.5695,-3.04820),(0.97717,0.02805),(0.85652,-3.03162),(16.318,-3.02055),(17.395,0.12277),(3.9691,-1.66776),(3.7251,-1.67361),(0.043532,0.04527)],
 1000:[(0.49954,-0.01723),(45.582,3.09418),(0.035287,0.09367),(6.577,-2.68914),(0.99359,0.00835),(4.01857,0.75343),(9.8451,2.79513),(10.514,-0.34497),(6.1023,-2.40972),(5.7152,-2.41224),(0.040902,0.06720)],
 10000:[(0.49163,-0.15698),(41.857,3.11186),(0.10139,0.08407),(23.0529,-2.71625),(0.99566,0.00101),(6.72043,-0.52401),(2.4639,1.86096),(2.6351,-1.26549),(40.535,-1.74181),(37.904,-1.75705),(0.044438,0.01546)]
}
# Full-path measured values from the same matrix report: (magnitude, phase radians).
REFERENCE={100:(80.574,-1.28754),1000:(103.709,1.69539),10000:(2856.973,-0.06574)}
NAMES=["jack_to_v1a_grid","v1a_grid_to_plate","tone_stack","v1b_wiper_to_plate","v1b_to_dry_coupling","dry_to_mix","mix_to_pi_hot","mix_to_pi_cold","pi_hot_to_output_hot","pi_cold_to_output_cold","output_diff_to_ot_secondary"]
def polar(pair): return pair[0]*cmath.exp(1j*pair[1])
def main():
 out=Path("artifacts/r0.7-hf-closure"); out.mkdir(parents=True,exist_ok=True)
 rows=[]
 for f, vals in DATA.items():
  h=[polar(x) for x in vals]
  upstream=math.prod(h[:6])
  hot=h[6]*h[8]
  cold=h[7]*h[9]
  differential=(hot-cold)*h[10]
  reconstructed=upstream*differential
  ref=polar(REFERENCE[f])
  mag_err=(abs(reconstructed)/abs(ref)-1)*100
  phase_err=math.degrees(cmath.phase(reconstructed/ref))
  rows.append({"frequency_hz":f,"upstream_to_mix_mag":abs(upstream),"hot_branch_mag":abs(hot),"cold_branch_mag":abs(cold),"differential_to_secondary_mag":abs(differential),"reconstructed_mag":abs(reconstructed),"reference_mag":abs(ref),"magnitude_error_percent":mag_err,"reconstructed_phase_rad":cmath.phase(reconstructed),"reference_phase_rad":cmath.phase(ref),"phase_error_deg":phase_err})
  if abs(mag_err)>0.02 or abs(phase_err)>0.01:
   raise SystemExit(f"FAIL {f} Hz: magnitude error {mag_err:.6g}%, phase error {phase_err:.6g} deg")
 with (out/"closure.csv").open("w",newline="") as fp:
  w=csv.DictWriter(fp,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
 (out/"closure.json").write_text(json.dumps({"test":"complex block-matrix closure","limits":{"magnitude_error_percent":0.02,"phase_error_deg":0.01},"results":rows,"status":"PASS"},indent=2)+"\n")
 for r in rows: print(f"PASS {r['frequency_hz']:>5} Hz | mag Δ={r['magnitude_error_percent']:+.6f}% | phase Δ={r['phase_error_deg']:+.6f}°")
 print("PASS: complex H(f) matrix reconstructs the measured full-connected response.")
if __name__=="__main__": main()
