#!/usr/bin/env python3
"""Generate a DC-only diagnostic copy of the complete R0.7 VIBRATO fixture."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=root/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
out=Path("artifacts/g1-dc")
out.mkdir(parents=True,exist_ok=True)
deck=src.read_text()
if deck.count(".control")!=1 or deck.count(".endc")!=1:
    raise SystemExit("Expected exactly one control block")
a=deck.index(".control")
b=deck.index(".endc",a)+len(".endc")
control=""".control
set noaskquit
set numdgt=10
echo === R0.7 VIBRATO OUTPUT QUARTET DC SCREEN/PLATE OPERATING POINT ===
op
print v(B) v(S7) v(S8) v(S9) v(S10)
print i(R_SCREEN_V7) i(R_SCREEN_V8) i(R_SCREEN_V9) i(R_SCREEN_V10)
print v(P7) v(P8) v(P9) v(P10)
print i(R_SENSE_P_V7) i(R_SENSE_P_V8) i(R_SENSE_P_V9) i(R_SENSE_P_V10)
print v(G7) v(G8) v(G9) v(G10)
quit
.endc"""
deck=deck[:a]+control+deck[b:]
(out/"AB763_R0.7_VIBRATO_G1_DC_DIAG_R0.1.cir").write_text(deck)
print("Generated one DC-only diagnostic deck; canonical circuits untouched.")
