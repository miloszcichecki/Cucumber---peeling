#!/usr/bin/env python3
"""Audit the exact Central Semiconductor 2N5087/2N5088 libraries used by C5."""
from hashlib import sha256
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
OUT = ROOT / "artifacts" / "C5_MODEL_AUDIT.md"

EXPECTED = {
    "2N5088.LIB": "b1c2a377017142e78dc7d2c3318c888617c82341055f91227471782ec4e6a7c0",
    "2N5087.LIB": "d8bc7b1771d656a0971c894515b070459a28289930c44edd7c17603d579fab09",
}
FIELDS = (
    "IS", "VAF", "BF", "NE", "ISE", "IKF", "BR", "RC", "RB",
    "CJC", "MJC", "VJC", "CJE", "MJE", "VJE", "TR", "TF",
    "ITF", "VTF", "XTF", "XTI", "EG", "XTB",
)


def logical_lines(source):
    current = ""
    for raw in source.splitlines():
        line = raw.strip()
        if not line or line.startswith(("*", ";", "$")):
            continue
        if line.startswith("+"):
            current += " " + line[1:].strip()
        else:
            if current:
                yield current
            current = line
    if current:
        yield current


def parse_models(path):
    models = []
    pattern = re.compile(
        r"^\\.model\\s+(\\S+)\\s+(NPN|PNP)\\b\\s*\\((.*)\\)\\s*$",
        re.IGNORECASE,
    )
    parameter = re.compile(r"([A-Za-z][A-Za-z0-9_]*)\\s*=\\s*([^\\s)]+)")
    for line in logical_lines(path.read_text(errors="replace")):
        match = pattern.match(line)
        if not match:
            continue
        params = {k.upper(): v for k, v in parameter.findall(match.group(3))}
        models.append((match.group(1), match.group(2).upper(), params))
    return models


def main():
    report = [
        "# C5 transistor model provenance audit",
        "",
        "This audit pins the exact Central Semiconductor library bytes used by the prior C5 crossover run.",
        "It reports the model declarations selected by the existing C5 generator (first NPN/PNP declaration) and all available device-model parameters.",
        "",
    ]
    failed = False
    for filename, expected_hash in EXPECTED.items():
        path = MODEL_DIR / filename
        if not path.exists():
            raise SystemExit(f"Missing downloaded model: {path}")
        digest = sha256(path.read_bytes()).hexdigest()
        match_hash = digest == expected_hash
        report += [
            f"## {filename}",
            "",
            f"- SHA-256: `{digest}`",
            f"- Prior C5 artifact SHA-256: `{expected_hash}`",
            f"- Byte-identical to prior C5 run: **{'YES' if match_hash else 'NO'}**",
            "",
        ]
        if not match_hash:
            failed = True
        models = parse_models(path)
        if not models:
            report += ["No .model NPN/PNP declarations parsed.", ""]
            failed = True
            continue
        target_type = "NPN" if "5088" in filename else "PNP"
        selected = next((m for m in models if m[1] == target_type), None)
        if selected is None:
            report += [f"No {target_type} declaration found.", ""]
            failed = True
            continue
        name, kind, params = selected
        report += [
            f"- First {kind} model selected by existing generator: `{name}`",
            f"- Number of parsed BJT model declarations in file: {len(models)}",
            "",
            "| Parameter | Library value |",
            "|---|---:|",
        ]
        for field in FIELDS:
            if field in params:
                report.append(f"| {field} | {params[field]} |")
        report.append("")
        if not {"IS", "BF", "VAF", "RC"}.issubset(params):
            report += ["**FAIL:** selected model is missing one or more required DC parameters (IS, BF, VAF, RC).", ""]
            failed = True

    report += [
        "## Disposition",
        "",
        "- This is a model-source/provenance check only; it is not a circuit PASS.",
        "- Any hash mismatch blocks candidate comparison until the changed vendor file is reviewed and the expected hash is deliberately updated.",
        "- The listed model values are the actual parsed library values, not values copied from a third-party model.",
        "",
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\\n".join(report))
    print(OUT.read_text())
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
