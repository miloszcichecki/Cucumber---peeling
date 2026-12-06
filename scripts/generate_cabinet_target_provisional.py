#!/usr/bin/env python3
"""Build a transparent first-order CAB-FENDER target from Jensen driver curves.

This is an engineering scenario, not a measured Twin/Bassman cabinet response.
It adds the difference between a simple finite-baffle shelf for the reproduction
baffle and the reference IEC/AES baffle, plus a bounded first-order open-back
dipole low-frequency term. Microphone and room responses are excluded.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "projects/cab-mic-rack-2u/DRIVER_NORMALIZED_TARGET_PROVISIONAL.csv"
OUTPUT = ROOT / "projects/cab-mic-rack-2u/CABINET_TARGET_PROVISIONAL.csv"
C = 343.0
TOLERANCE_PATH = 0.20

PROFILES = {
    "CAB-F1": {
        "width_m": 0.6223, "height_m": 0.4207, "depth_m": 0.267,
        "iec_width_m": 2.475, "driver_count": 2,
        "array_sensitivity_db_1w_total": 100.71,
        "cabinet": "Twin Reverb blackface 2x12 open-back; TAD reproduction geometry",
        "model_note": "IEC baffle proxy from AES2 12-inch standard-baffle dimensions"
    },
    "CAB-F2": {
        "width_m": 0.5334, "height_m": 0.5588, "depth_m": 0.267,
        "iec_width_m": 2.065, "driver_count": 4,
        "array_sensitivity_db_1w_total": 100.22,
        "cabinet": "Tweed Bassman 5F6-A 4x10 open-back floating baffle; TAD reproduction geometry",
        "model_note": "IEC baffle proxy from AES2 10-inch standard-baffle dimensions"
    },
}


def shelf_db(frequency: float, width_m: float) -> float:
    """Simple baffle-step shelf, low-frequency asymptote -6 dB, HF 0 dB."""
    fb = 115.0 / width_m
    return -6.0 / (1.0 + (frequency / fb) ** 2)


def dipole_db(frequency: float, fc: float) -> float:
    """First-order dipole low-frequency asymptote, normalized to 1 kHz."""
    def h(f: float) -> float:
        return 20.0 * math.log10(f / math.sqrt(f * f + fc * fc))
    return h(frequency) - h(1000.0)


def main() -> None:
    with SOURCE.open(newline="") as handle:
        source_rows = list(csv.DictReader(handle))

    out_rows = []
    for row in source_rows:
        profile = row["profile"]
        p = PROFILES[profile]
        f = float(row["frequency_Hz"])
        driver_db = float(row["relative_SPL_dB_vs_1kHz"])
        driver_unc = float(row["conservative_difference_uncertainty_dB"])

        # L_eff = baffle width + two cabinet-depth traversals is a declared
        # path-length proxy, not a measured rear-opening path.
        leff = p["width_m"] + 2.0 * p["depth_m"]
        fc_nom = C / (2.0 * math.pi * leff)
        fc_low = C / (2.0 * math.pi * (leff * (1.0 + TOLERANCE_PATH)))
        fc_high = C / (2.0 * math.pi * (leff * (1.0 - TOLERANCE_PATH)))

        baffle_delta = shelf_db(f, p["width_m"]) - shelf_db(f, p["iec_width_m"])
        dip_nom = dipole_db(f, fc_nom)
        dip_low = dipole_db(f, fc_low)
        dip_high = dipole_db(f, fc_high)

        delta_nom = baffle_delta + dip_nom
        delta_min = baffle_delta + min(dip_low, dip_high)
        delta_max = baffle_delta + max(dip_low, dip_high)

        out_rows.append({
            "profile": profile,
            "driver": row["driver"],
            "frequency_Hz": f"{f:g}",
            "driver_relative_dB_vs_1k": f"{driver_db:g}",
            "baffle_delta_dB": f"{baffle_delta:.2f}",
            "open_back_delta_nominal_dB": f"{dip_nom:.2f}",
            "open_back_delta_min_dB": f"{min(dip_low, dip_high):.2f}",
            "open_back_delta_max_dB": f"{max(dip_low, dip_high):.2f}",
            "cabinet_delta_nominal_dB": f"{delta_nom:.2f}",
            "cabinet_delta_min_dB": f"{delta_min:.2f}",
            "cabinet_delta_max_dB": f"{delta_max:.2f}",
            "cabinet_target_nominal_dB_vs_1k": f"{driver_db + delta_nom:.2f}",
            "cabinet_target_min_dB_vs_1k": f"{driver_db + delta_min - driver_unc:.2f}",
            "cabinet_target_max_dB_vs_1k": f"{driver_db + delta_max + driver_unc:.2f}",
            "driver_read_uncertainty_dB": f"{driver_unc:.2f}",
            "nominal_open_back_fc_Hz": f"{fc_nom:.2f}",
            "open_back_fc_range_Hz": f"{fc_low:.2f}..{fc_high:.2f}",
            "ideal_array_sensitivity_dB_1W_total_1m": f"{p['array_sensitivity_db_1w_total']:.2f}",
            "status": "PROVISIONAL_GEOMETRY_SCENARIO_NOT_MEASURED",
        })

    fields = list(out_rows[0])
    with OUTPUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\\n")
        writer.writeheader()
        writer.writerows(out_rows)
    print(f"Wrote {len(out_rows)} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
