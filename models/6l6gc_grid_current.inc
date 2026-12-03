* AB763 project extension: 6L6GC control-grid current.
* Base plate/screen model remains the imported CC0 6L6GC Koren fit.
* The base model omits G1 current; that omission caused unrealistic positive
* grid excursions in the closed-loop transient diagnostic.
* This bounded diode branch supplies a first-order G1-to-cathode conduction
* path only when G1 becomes positive. It is not a full grid-current curve fit.
* Nominal fit is intentionally conservative; sweep Is/N/Rs against RCA curves.
.model DGRID6L6 D(Is=1e-12 N=1.5 Rs=1k Cjo=5p)
.subckt 6L6GC_G1CURRENT P G2 G1 K
XCORE P G2 G1 K 6L6GC
D_G1_GRID G1 K DGRID6L6
.ends 6L6GC_G1CURRENT
