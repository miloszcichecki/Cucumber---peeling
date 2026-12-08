#!/usr/bin/env python3
"""Single-layer CAB-FENDER autoroute pass using pinned Freerouting CLI."""
import os
import re
import subprocess
import pcbnew

ROOT = os.path.dirname(os.path.abspath(__file__))
BOARD_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
REPORT_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt")
DSN_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_INPUT_R0.1.dsn")
SES_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_OUTPUT_R0.1.ses")
LOG_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_LOG_R0.1.txt")
BIN_ROOT = os.environ.get("FREEROUTING_DIR", "/opt/freerouting")

def append_report(message):
    with open(REPORT_PATH, "a", encoding="utf-8") as f:
        f.write("\nFREEROUTING SINGLE-LAYER PASS R0.1\n")
        f.write(message.rstrip() + "\n")

def find_router():
    explicit = os.environ.get("FREEROUTING_BIN")
    if explicit and os.path.isfile(explicit):
        return explicit
    candidates = []
    for base, _, files in os.walk(BIN_ROOT):
        for name in files:
            full = os.path.join(base, name)
            if name in ("freerouting-cli", "freerouting") and os.access(full, os.X_OK):
                candidates.append(full)
    if len(candidates) != 1:
        raise RuntimeError("Expected one native Freerouting CLI in %s, found %r" % (BIN_ROOT, candidates))
    return candidates[0]

def footprint_signature(board):
    out = {}
    for fp in board.GetFootprints():
        p = fp.GetPosition()
        out[fp.GetReference()] = (
            pcbnew.ToMM(p.x), pcbnew.ToMM(p.y),
            round(fp.GetOrientationDegrees(), 4)
        )
    return out

def main():
    board = pcbnew.LoadBoard(BOARD_PATH)
    if board is None:
        raise RuntimeError("Cannot load CAB-FENDER board: " + BOARD_PATH)
    # Force the native KiCad stack to one copper layer before DSN export.
    # Merely asking Freerouting to mark one of two DSN layers non-routable is
    # insufficient: its SES importer may still materialize the second layer.
    settings = board.GetDesignSettings()
    settings.SetCopperLayerCount(1)
    if settings.GetCopperLayerCount() != 1 or settings.IsLayerEnabled(pcbnew.B_Cu):
        raise RuntimeError("Could not establish a native F.Cu-only KiCad stack")
    before = footprint_signature(board)

    for path in (DSN_PATH, SES_PATH):
        if os.path.exists(path):
            os.remove(path)
    if not pcbnew.ExportSpecctraDSN(board, DSN_PATH):
        raise RuntimeError("KiCad Specctra DSN export failed")

    router = find_router()
    command = [
        router, "-de", DSN_PATH, "-do", SES_PATH,
        "--gui.enabled=false",
        "--router.allowed_via_types=false",
        # KiCad DSN order is F.Cu then B.Cu: route only the top copper layer.
        "--router.layers.routable=true,false",
        "--router.autorouter.max_passes=40",
        "--router.autorouter.stagnation_pass_limit=8",
        "--router.optimizer.enabled=false",
        "--router.copperToEdgeClearanceUm=500",
        "--feature_flags.offline_mode=true",
        "--usage_and_diagnostic_data.basic_telemetry=false",
    ]
    with open(LOG_PATH, "w", encoding="utf-8") as log:
        log.write("COMMAND: " + " ".join(command) + "\n")
        log.flush()
        result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT,
                                timeout=1500, check=False)

    if not os.path.isfile(SES_PATH) or os.path.getsize(SES_PATH) < 100:
        raise RuntimeError("Freerouting produced no usable SES file; see " + LOG_PATH)
    if not pcbnew.ImportSpecctraSES(board, SES_PATH):
        raise RuntimeError("KiCad rejected the Freerouting SES session; original PCB retained")

    after = footprint_signature(board)
    if before != after:
        raise RuntimeError("Freerouting SES moved one or more footprints; refusing to save changed placement")

    vias = [t for t in board.GetTracks() if t.GetClass() == "PCB_VIA"]
    non_front = [t for t in board.GetTracks()
                 if t.GetClass() != "PCB_VIA" and t.GetLayer() != pcbnew.F_Cu]
    if vias or non_front:
        raise RuntimeError("Single-sided contract violation: %d vias, %d non-F.Cu tracks" %
                           (len(vias), len(non_front)))

    if not pcbnew.SaveBoard(BOARD_PATH, board):
        raise RuntimeError("Could not save routed CAB-FENDER board")

    tracks = len([t for t in board.GetTracks() if t.GetClass() != "PCB_VIA"])
    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        report = f.read()
    report = re.sub(r"F\.Cu tracks: \d+; vias: 0\.",
                    "F.Cu tracks: %d; vias: 0." % tracks, report)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report)
    append_report(
        "Freerouting CLI exit code: %d\n"
        "Imported F.Cu track count: %d; vias: 0; non-F.Cu tracks: 0.\n"
        "Footprint positions/orientations unchanged. Remaining unconnected pads and all DRC violations are reported by KiCad DRC.\n"
        "Autorouter log: CAB_FENDER_CARD_R07_FREEROUTING_LOG_R0.1.txt" % (result.returncode, tracks)
    )
    print("FREEROUTING_IMPORTED tracks=%d vias=0 exit=%d" % (tracks, result.returncode))

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        message = "NO ROUTE IMPORTED; original F.Cu board retained. Reason: %s" % exc
        append_report(message)
        print(message)
