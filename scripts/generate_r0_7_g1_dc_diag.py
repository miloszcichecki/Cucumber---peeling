#!/usr/bin/env python3
"""Generate a DC-only diagnostic from the canonical connected R0.7 VIBRATO fixture."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=root/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
out=Path("artifacts/g1-dc"); out.mkdir(parents=True,exist_ok=True)
deck=src.read_text()
if deck.count(".control")!=1 or deck.count(".endc")!=1: raise SystemExit("Expected exactly one control block")
a=deck.index(".control"); b=deck.index(".endc",a)+len(".endc")
control=""".control
set noaskquit
set numdgt=10
echo === FACTORY B RAIL TO FOUR INDIVIDUAL 470R SCREEN FEEDS: DC OP ===
op
print v(B) v(S7) v(S8) v(S9) v(S10)
let VSCR_DROP7 = v(B)-v(S7)
let VSCR_DROP8 = v(B)-v(S8)
let VSCR_DROP9 = v(B)-v(S9)
let VSCR_DROP10 = v(B)-v(S10)
let ISCR_EST7 = VSCR_DROP7/470
let ISCR_EST8 = VSCR_DROP8/470
let ISCR_EST9 = VSCR_DROP9/470
let ISCR_EST10 = VSCR_DROP10/470
print VSCR_DROP7 VSCR_DROP8 VSCR_DROP9 VSCR_DROP10
print ISCR_EST7 ISCR_EST8 ISCR_EST9 ISCR_EST10
print v(P7) v(P8) v(P9) v(P10)
print v(G7) v(G8) v(G9) v(G10)
quit
.endc"""
(out/"AB763_R0.7_VIBRATO_G1_DC_DIAG_R0.2.cir").write_text(deck[:a]+control+deck[b:])
print("Generated DC-only diagnostic; screen current inferred from 470R voltage drop; canonical circuit unchanged.")
