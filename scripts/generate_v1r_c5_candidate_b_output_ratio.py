#!/usr/bin/env python3
"""Generate candidate-B mirror-ratio decks at the DC-valid 8.20 kΩ set point.

Only the output PNP emitter resistor is varied. The reference branch, single
NPN sink, port fixture and measurement definition remain fixed. The sweep is
intended to improve current balance, not to fit ZKA.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "build" / "v1r_c5_candidate_b_pnp_mirror" / "C5_CANDIDATE_B_RSET_8200.cir"
OUT = ROOT / "build" / "v1r_c5_candidate_b_output_ratio"
VALUES = ("2.47k", "2.48k", "2.49k", "2.50k", "2.51k", "2.52k", "2.53k")


def main():
    source = BASE.read_text()
    old_line = "R_PLOAD_E VP PLOAD_E 2.5k"
    if source.count(old_line) != 1:
        raise SystemExit("Expected exactly one output PNP emitter resistor")
    OUT.mkdir(parents=True, exist_ok=True)
    for value in VALUES:
        label = value.replace(".", "p")
        deck = source.replace(old_line, f"R_PLOAD_E VP PLOAD_E {value}", 1)
        deck = deck.replace(
            "echo === C5 CANDIDATE B R_PLOAD_SET=8200 OHM ===",
            f"echo === CANDIDATE B OUTPUT PNP RE={value} ===",
        )
        deck = deck.replace(
            "artifacts/C5_CANDIDATE_B_RSET_8200_TRAN.dat",
            f"artifacts/C5_CANDIDATE_B_RE_{label}_TRAN.dat",
        )
        (OUT / f"C5_CANDIDATE_B_RE_{label}.cir").write_text(deck)
    print(f"Generated {len(VALUES)} candidate-B output-ratio decks")


if __name__ == "__main__":
    main()
