#!/usr/bin/env python3
"""F.Cu-only CAB-FENDER routing in isolated Twin, Bassman and shared-net passes."""
import os
import re
import gc
import shutil
import sys
import subprocess
import traceback
import time
import pcbnew

ROOT = os.path.dirname(os.path.abspath(__file__))
BOARD_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
REPORT_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt")
DSN_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_INPUT_R0.1.dsn")
SES_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_OUTPUT_R0.1.ses")
LOG_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_LOG_R0.1.txt")
MASTER_BACKUP_PATH = os.path.join(ROOT, "CAB_FENDER_CARD_R07_PLACEMENT_PRE_PARTITIONED.kicad_pcb")
BIN_ROOT = os.environ.get("FREEROUTING_DIR", "/opt/freerouting")
TIMEOUT_SECONDS = 600
DOMAINS = ("TWIN", "BASSMAN", "SHARED")
SHARED_NETS = {"+12V", "-12V", "PWR_0V", "AGND"}

def append_report(message):
    with open(REPORT_PATH, "a", encoding="utf-8") as f:
        f.write("\nFREEROUTING PARTITIONED F.CU-ONLY DSN PASS R0.4\n")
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

def balanced_end(data, start):
    depth = 0
    quoted = False
    escaped = False
    for i in range(start, len(data)):
        ch = data[i]
        if quoted:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                quoted = False
            continue
        if ch == '"':
            quoted = True
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return i + 1
    raise RuntimeError("Unbalanced Specctra DSN expression at byte %d" % start)

def restrict_dsn_to_front_layer(path):
    """Remove B.Cu and via declarations from KiCad's exported DSN."""
    with open(path, "r", encoding="utf-8") as f:
        data = f.read()
    start = data.find("(layer B.Cu")
    if start < 0:
        raise RuntimeError("Exported DSN has no B.Cu layer block to remove")
    end = balanced_end(data, start)
    data = data[:start] + data[end:]
    data = "\n".join(line for line in data.splitlines() if not line.strip().startswith("(via ")) + "\n"
    if "(layer B.Cu" in data or "(via " in data or "(layer F.Cu" not in data:
        raise RuntimeError("DSN F.Cu-only layer filtering did not validate")
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)

def classify_net(name):
    if name in SHARED_NETS:
        return "SHARED"
    if name in ("IN_TWIN", "TW_JACK") or name.startswith(("T", "TW_")):
        return "TWIN"
    if name in ("IN_BASS", "BASS_JACK") or name.startswith(("B", "BASS_")):
        return "BASSMAN"
    raise RuntimeError("Unclassified CAB-FENDER net; refusing to omit it: " + name)

def restrict_dsn_to_domain(path, domain):
    """Keep only the selected domain's pad pins; other copper stays as a fixed obstacle."""
    with open(path, "r", encoding="utf-8") as f:
        data = f.read()
    network_start = data.find("(network")
    if network_start < 0:
        raise RuntimeError("Specctra DSN has no network section")
    network_end = balanced_end(data, network_start)
    network = data[network_start:network_end]
    class_start = network.find("(class ")
    if class_start < 0:
        raise RuntimeError("Specctra network section has no net class")
    net_matches = list(re.finditer(r"\(net\s+([^\s()]+)", network[:class_start]))
    if not net_matches:
        raise RuntimeError("No nets found in Specctra network section")
    spans = []
    selected = []
    all_names = []
    for match in net_matches:
        name = match.group(1)
        start = match.start()
        end = balanced_end(network, start)
        all_names.append(name)
        if classify_net(name) == domain:
            selected.append(name)
        else:
            block = network[start:end]
            pins = re.search(r"\(pins\b", block)
            if pins:
                pins_start = pins.start()
                pins_end = balanced_end(block, pins_start)
                replacement = block[:pins_start] + "(pins)" + block[pins_end:]
                spans.append((start, end, replacement))
    if not selected:
        raise RuntimeError("No nets selected for routing domain " + domain)
    for start, end, replacement in reversed(spans):
        network = network[:start] + replacement + network[end:]
    data = data[:network_start] + network + data[network_end:]
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)
    return selected, len(all_names)

def remove_zero_length_tracks(board):
    removed = []
    min_len = pcbnew.FromMM(0.01)
    for track in board.GetTracks():
        if track.GetClass() == "PCB_VIA":
            continue
        dx = track.GetEnd().x - track.GetStart().x
        dy = track.GetEnd().y - track.GetStart().y
        if dx * dx + dy * dy <= min_len * min_len:
            removed.append(track)
    for track in removed:
        board.Remove(track)
    return len(removed)

def validate_single_sided(board):
    vias = [t for t in board.GetTracks() if t.GetClass() == "PCB_VIA"]
    non_front = [t for t in board.GetTracks()
                 if t.GetClass() != "PCB_VIA" and t.GetLayer() != pcbnew.F_Cu]
    if vias or non_front:
        raise RuntimeError("Single-sided contract violation: %d vias, %d non-F.Cu tracks" %
                           (len(vias), len(non_front)))

def main():
    board = pcbnew.LoadBoard(BOARD_PATH)
    if board is None:
        raise RuntimeError("Cannot load CAB-FENDER board: " + BOARD_PATH)
    before = footprint_signature(board)
    if os.path.exists(MASTER_BACKUP_PATH):
        # Recover an interrupted previous run before taking a fresh snapshot.
        shutil.copyfile(MASTER_BACKUP_PATH, BOARD_PATH)
        os.remove(MASTER_BACKUP_PATH)
    shutil.copyfile(BOARD_PATH, MASTER_BACKUP_PATH)
    router = find_router()
    stage_results = []
    original_tracks = len([t for t in board.GetTracks() if t.GetClass() != "PCB_VIA"])

    # Preserve the unfiltered, full-board DSN as the canonical input diagnostic.
    if not pcbnew.ExportSpecctraDSN(board, DSN_PATH):
        raise RuntimeError("KiCad Specctra DSN export failed")
    restrict_dsn_to_front_layer(DSN_PATH)

    with open(LOG_PATH, "w", encoding="utf-8") as combined:
        combined.write("CAB-FENDER PARTITIONED F.CU-ONLY ROUTING R0.5\n")
        combined.write("Domains: Twin, Bassman, then shared rails/reference. Each pass sees previously imported copper as obstacles.\n")
        combined.write("Only the selected domain's pad pins are exposed to the router; all other copper remains fixed.\n")
        combined.write("No vias; F.Cu only; footprint locations locked. Per-domain timeout: %d s.\n" % TIMEOUT_SECONDS)
        combined.flush()

        for domain in DOMAINS:
            # Use only the board object freshly reloaded and verified after the
            # preceding import. Do not repeatedly LoadBoard while a stale SWIG
            # BOARD wrapper remains alive.
            if board is None or not hasattr(board, "GetFootprints"):
                raise RuntimeError("No verified current KiCad board before " + domain)
            if before != footprint_signature(board):
                raise RuntimeError("Footprint geometry changed before " + domain)
            stage_dsn = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_%s_R0.1.dsn" % domain)
            stage_ses = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_%s_R0.1.ses" % domain)
            stage_log = os.path.join(ROOT, "CAB_FENDER_CARD_R07_FREEROUTING_%s_R0.1.log" % domain)
            for path in (stage_dsn, stage_ses, stage_log):
                if os.path.exists(path):
                    os.remove(path)
            if not pcbnew.ExportSpecctraDSN(board, stage_dsn):
                stage_results.append((domain, False, "DSN export failed", 0, 0))
                combined.write("\n=== %s: DSN EXPORT FAILED ===\n" % domain)
                combined.flush()
                continue
            restrict_dsn_to_front_layer(stage_dsn)
            try:
                selected, total = restrict_dsn_to_domain(stage_dsn, domain)
            except Exception as exc:
                stage_results.append((domain, False, str(exc), 0, 0))
                combined.write("\n=== %s: FILTER FAILED: %s ===\n" % (domain, exc))
                combined.flush()
                continue

            command = [
                router, "-de", stage_dsn, "-do", stage_ses,
                "--gui.enabled=false",
                "--router.allowed_via_types=false",
                "--router.autorouter.max_passes=40",
                "--router.autorouter.stagnation_pass_limit=8",
                "--router.optimizer.enabled=false",
                "--router.copperToEdgeClearanceUm=500",
                "--feature_flags.offline_mode=true",
                "--usage_and_diagnostic_data.basic_telemetry=false",
            ]
            started = time.monotonic()
            timed_out = False
            try:
                with open(stage_log, "w", encoding="utf-8") as log:
                    log.write("DOMAIN=%s SELECTED_NETS=%d TOTAL_NETS=%d\nCOMMAND: %s\n" %
                              (domain, len(selected), total, " ".join(command)))
                    log.flush()
                    result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT,
                                             timeout=TIMEOUT_SECONDS, check=False)
                exit_code = result.returncode
            except subprocess.TimeoutExpired:
                timed_out = True
                exit_code = -1
            elapsed = time.monotonic() - started

            imported = False
            removed_zero = 0
            reason = ""
            backup_path = os.path.join(ROOT, "CAB_FENDER_CARD_R07_PLACEMENT_PRE_%s.kicad_pcb" % domain)
            if timed_out:
                reason = "router timed out after %d s; SES not imported" % TIMEOUT_SECONDS
            elif not os.path.isfile(stage_ses) or os.path.getsize(stage_ses) < 100:
                reason = "router produced no usable SES"
            else:
                phase = "fresh-process SES import"
                try:
                    worker = os.path.join(ROOT, "import_cab_fender_ses_worker.py")
                    result = subprocess.run(
                        [sys.executable, worker, domain, stage_ses],
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                        text=True, check=False
                    )
                    if result.stdout:
                        combined.write(result.stdout.rstrip() + "\n")
                    if result.returncode != 0:
                        raise RuntimeError("SES worker exited %d" % result.returncode)
                    phase = "release stale SWIG board and reload for verification"
                    del board
                    gc.collect()
                    verify_board = pcbnew.LoadBoard(BOARD_PATH)
                    if verify_board is None or not hasattr(verify_board, "GetFootprints"):
                        raise RuntimeError("Could not reload imported board in parent process")
                    if before != footprint_signature(verify_board):
                        raise RuntimeError("Freerouting moved one or more footprints")
                    phase = "single-sided verification"
                    validate_single_sided(verify_board)
                    phase = "remove zero-length tracks"
                    removed_zero = remove_zero_length_tracks(verify_board)
                    phase = "save verified board"
                    if not pcbnew.SaveBoard(BOARD_PATH, verify_board):
                        raise RuntimeError("Could not save verified board after " + domain)
                    board = verify_board
                    del verify_board
                    imported = True
                except Exception as exc:
                    reason = "SES import/validation failed during %s: %s\n%s" % (
                        phase, repr(exc), traceback.format_exc()
                    )
                    if os.path.isfile(backup_path):
                        try:
                            shutil.copyfile(backup_path, BOARD_PATH)
                        except Exception as restore_exc:
                            reason += "; rollback failed: " + repr(restore_exc) + "\n" + traceback.format_exc()
                            with open(LOG_PATH, "a", encoding="utf-8") as diagnostic:
                                diagnostic.write("\nROLLBACK ERROR %s: %s\n" % (domain, repr(restore_exc)))
                            raise RuntimeError(reason)
                finally:
                    if os.path.exists(backup_path):
                        os.remove(backup_path)

            if imported:
                shutil.copyfile(stage_ses, SES_PATH)
            stage_results.append((domain, imported, reason or "exit=%d" % exit_code,
                                  len(selected), removed_zero))
            combined.write("\n=== %s ===\n" % domain)
            combined.write("Selected nets: %d / %d\n" % (len(selected), total))
            combined.write("Elapsed: %.1f s; CLI exit: %d; imported: %s; zero-length tracks removed: %d\n" %
                           (elapsed, exit_code, imported, removed_zero))
            if reason:
                combined.write("Result: %s\n" % reason)
            if os.path.isfile(stage_log):
                with open(stage_log, "r", encoding="utf-8", errors="replace") as log:
                    combined.write(log.read())
            combined.flush()

    successes = sum(1 for r in stage_results if r[1])
    if successes != len(DOMAINS):
        raise RuntimeError("Only %d/%d CAB domains imported; restoring original board and failing CI" %
                           (successes, len(DOMAINS)))
    if board is None or not hasattr(board, "GetFootprints"):
        raise RuntimeError("No verified final CAB-FENDER KiCad board")
    if before != footprint_signature(board):
        raise RuntimeError("Freerouting moved one or more footprints")
    validate_single_sided(board)
    if not pcbnew.SaveBoard(BOARD_PATH, board):
        raise RuntimeError("Could not save final routed CAB-FENDER board")
    final_tracks = len([t for t in board.GetTracks() if t.GetClass() != "PCB_VIA"])
    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        report = f.read()
    report = re.sub(r"F\.Cu tracks: \d+; vias: 0\.",
                    "F.Cu tracks: %d; vias: 0." % final_tracks, report)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report)
    summary = [
        "Original F.Cu tracks: %d; final F.Cu tracks: %d; net domains imported: %d/3." %
        (original_tracks, final_tracks, successes),
        "F.Cu only; vias: 0; non-F.Cu tracks: 0; footprint positions/orientations unchanged.",
    ]
    for domain, imported, detail, selected_count, removed_zero in stage_results:
        summary.append("%s: selected %d nets; imported=%s; %s; removed zero-length tracks=%d." %
                       (domain, selected_count, imported, detail, removed_zero))
    append_report("\n".join(summary))
    if os.path.exists(MASTER_BACKUP_PATH):
        os.remove(MASTER_BACKUP_PATH)
    print("CAB_FENDER_PARTITIONED_ROUTING tracks=%d imported_domains=%d/3" %
          (final_tracks, successes))

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        message = "PARTITIONED ROUTING FAILED; restoring original F.Cu board. Reason: %s" % exc
        try:
            if os.path.isfile(MASTER_BACKUP_PATH):
                shutil.copyfile(MASTER_BACKUP_PATH, BOARD_PATH)
                os.remove(MASTER_BACKUP_PATH)
                message += "\nOriginal pre-routing board restored."
        except Exception as restore_exc:
            message += "\nFATAL: original-board rollback failed: %r" % restore_exc
        append_report(message)
        print(message, file=sys.stderr)
        sys.exit(1)
