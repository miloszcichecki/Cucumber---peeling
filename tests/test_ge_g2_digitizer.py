import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.digitize_ge_g2_pixels import axis_value, convert, load_calibration


class DigitizerTests(unittest.TestCase):
    def test_axis_mapping_handles_inverted_image_y(self):
        axis = {"pixel_at_min": 900, "pixel_at_max": 100, "value_min": 0, "value_max": 50}
        self.assertAlmostEqual(axis_value(500, axis, "y"), 25.0)

    def test_convert_preserves_pixels_and_calibrates_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            raster = root / "page6.png"
            raster.write_bytes(b"synthetic-raster-for-unit-test")
            digest = hashlib.sha256(raster.read_bytes()).hexdigest()
            cal = {
                "source_pdf_url": "https://www.r-type.org/pdfs/6l6gc.pdf",
                "source_page": 6, "drawing": "K-55611-TD58-7",
                "graph": "AVERAGE SCREEN CHARACTERISTICS",
                "curve": "Ec2=250 V; Ec1=0 V",
                "raster_file": str(raster), "raster_sha256": digest,
                "raster_width_px": 1000, "raster_height_px": 1000,
                "x_axis": {"pixel_at_min": 100, "pixel_at_max": 900, "value_min": 0, "value_max": 700},
                "y_axis": {"pixel_at_min": 900, "pixel_at_max": 100, "value_min": 0, "value_max": 50},
            }
            cal_path = root / "cal.json"
            cal_path.write_text(json.dumps(cal), encoding="utf-8")
            picks = root / "picks.csv"
            with picks.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "point_id", "x_px", "y_px", "reading_uncertainty_x_px",
                    "reading_uncertainty_y_px", "status"])
                writer.writeheader()
                writer.writerow({"point_id": "P1", "x_px": 500, "y_px": 500,
                                 "reading_uncertainty_x_px": 2, "reading_uncertainty_y_px": 3,
                                 "status": "test"})
            loaded = load_calibration(cal_path)
            rows = convert(loaded, picks)
            self.assertEqual(len(rows), 1)
            self.assertAlmostEqual(float(rows[0]["Va_V"]), 350.0)
            self.assertAlmostEqual(float(rows[0]["Ig2_mA"]), 25.0)
            self.assertEqual(rows[0]["x_px"], "500.000")

    def test_rejects_raster_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            raster = root / "page.png"
            raster.write_bytes(b"actual")
            cal = {
                "source_pdf_url": "x", "source_page": 4, "drawing": "x",
                "graph": "x", "curve": "x", "raster_file": str(raster),
                "raster_sha256": "0" * 64, "raster_width_px": 10, "raster_height_px": 10,
                "x_axis": {}, "y_axis": {},
            }
            path = root / "cal.json"
            path.write_text(json.dumps(cal), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                load_calibration(path)


if __name__ == "__main__":
    unittest.main()
