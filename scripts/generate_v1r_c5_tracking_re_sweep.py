#!/usr/bin/env python3
"""Generate isolated candidate-C lower-emitter-resistor sweep decks.

All other circuit values and the fixture remain identical to the corrected
candidate-C baseline. These are exploratory decks; no value is promoted.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "build" / "v1r_c5_tracking_cascode" / "C5_C_TRACKING_CASCODE.cir"
OUT = ROOT / "build" / "v1r_c5_tracking_re_sweep"
VALUES_OHM = (620, 625, 630, 635, 640, 645, 650, 660, 680, 700, 750, 820, 910, 1000)


def main():
    source = BASE.read_text()
    old_line = "R_NLOAD_E NLOAD_E KA 620"
    if source.count(old_line) != 1:
        raise SystemExit("Expected exactly one baseline R_NLOAD_E 620 line")
    OUT.mkdir(parents=True, exist_ok=True)
    for value in VALUES_OHM:
        deck = source.replace(old_line, f"R_NLOAD_E NLOAD_E KA {value}", 1)
        deck = deck.replace(
            "wrdata artifacts/C5_CANDIDATE_C_TRACKING_TRAN.dat",
            f"wrdata artifacts/C5_C_TRACKING_RE_{value}_TRAN.dat",
        )
        deck = deck.replace(
            "echo === C5 CANDIDATE C TRACKING CASCODE ===",
            f"echo === C5 C TRACKING CASCODE R_NLOAD_E={value} OHM ===",
        )
        (OUT / f"C5_C_TRACKING_RE_{value}.cir").write_text(deck)
    print(f"Generated {len(VALUES_OHM)} isolated R_NLOAD_E sweep decks")


if __name__ == "__main__":
    main()
