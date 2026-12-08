#!/usr/bin/env python3
"""Single-layer Freerouting pass for the partially routed MAINBOARD."""
import os
import subprocess
import pcbnew

def restrict_dsn_to_front_layer(path):
    """Keep only F.Cu in the DSN; SES then cannot import B.Cu tracks."""
    with open(path, "r", encoding="utf-8") as f:
        data = f.read()
    start = data.find("(layer B.Cu")
    if start < 0:
        raise RuntimeError("Exported DSN has no B.Cu layer block to remove")
    depth = 0
    quoted = False
    escaped = False
    end = None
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
                end = i + 1
                break
    if end is None:
        raise RuntimeError("Could not parse exported DSN B.Cu layer block")
    data = data[:start] + data[end:]
    lines = [line for line in data.splitlines() if not line.strip().startswith("(via ")]
    data = "\n".join(lines) + "\n"
    if "(layer B.Cu" in data or "(via " in data:
        raise RuntimeError("DSN still contains a B.Cu layer or via declaration")
    if "(layer F.Cu" not in data:
        raise RuntimeError("DSN lost its F.Cu layer declaration")
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)
ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD_PATH=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb")
REPORT_PATH=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt")
DSN_PATH=os.path.join(ROOT,"MAINBOARD_FREEROUTING_INPUT_R0.1.dsn")
SES_PATH=os.path.join(ROOT,"MAINBOARD_FREEROUTING_OUTPUT_R0.1.ses")
LOG_PATH=os.path.join(ROOT,"MAINBOARD_FREEROUTING_LOG_R0.1.txt")
BIN_ROOT=os.environ.get("FREEROUTING_DIR","/opt/freerouting")

def signature(board):
    out={}
    for fp in board.GetFootprints():
        p=fp.GetPosition()
        out[fp.GetReference()]=(pcbnew.ToMM(p.x),pcbnew.ToMM(p.y),round(fp.GetOrientationDegrees(),4))
    return out

def find_router():
    explicit=os.environ.get("FREEROUTING_BIN")
    if explicit and os.path.isfile(explicit):
        return explicit
    found=[]
    for base,_,files in os.walk(BIN_ROOT):
        for name in files:
            full=os.path.join(base,name)
            if name in ("freerouting-cli","freerouting") and os.access(full,os.X_OK):
                found.append(full)
    if len(found)!=1:
        raise RuntimeError("Expected one native Freerouting CLI in %s, found %r"%(BIN_ROOT,found))
    return found[0]

def append_report(message):
    with open(REPORT_PATH,"a",encoding="utf-8") as f:
        f.write("\nMAINBOARD FREEROUTING SINGLE-LAYER PASS R0.1\n")
        f.write(message.rstrip()+"\n")

def main():
    board=pcbnew.LoadBoard(BOARD_PATH)
    if board is None:
        raise RuntimeError("Cannot load MAINBOARD: "+BOARD_PATH)
    # KiCad's native board stack has a two-copper-layer minimum. Restrict
    # the exported DSN to F.Cu so SES cannot contain B.Cu copper objects.
    before=signature(board)
    for path in (DSN_PATH,SES_PATH):
        if os.path.exists(path):
            os.remove(path)
    if not pcbnew.ExportSpecctraDSN(board,DSN_PATH):
        raise RuntimeError("KiCad Specctra DSN export failed for MAINBOARD")
    restrict_dsn_to_front_layer(DSN_PATH)
    command=[
        find_router(),"-de",DSN_PATH,"-do",SES_PATH,
        "--gui.enabled=false",
        "--router.allowed_via_types=false",
        "--router.autorouter.max_passes=60",
        "--router.autorouter.stagnation_pass_limit=12",
        "--router.optimizer.enabled=false",
        "--router.copperToEdgeClearanceUm=500",
        "--feature_flags.offline_mode=true",
        "--usage_and_diagnostic_data.basic_telemetry=false",
    ]
    with open(LOG_PATH,"w",encoding="utf-8") as log:
        log.write("COMMAND: "+" ".join(command)+"\n")
        log.flush()
        result=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,timeout=1500,check=False)
    if not os.path.isfile(SES_PATH) or os.path.getsize(SES_PATH)<100:
        raise RuntimeError("Freerouting produced no usable MAINBOARD SES; see "+LOG_PATH)
    if not pcbnew.ImportSpecctraSES(board,SES_PATH):
        raise RuntimeError("KiCad rejected MAINBOARD SES; original board retained")
    if before!=signature(board):
        raise RuntimeError("Freerouting moved MAINBOARD footprints; refusing to save")
    vias=[t for t in board.GetTracks() if t.GetClass()=="PCB_VIA"]
    non_front=[t for t in board.GetTracks() if t.GetClass()!="PCB_VIA" and t.GetLayer()!=pcbnew.F_Cu]
    if vias or non_front:
        raise RuntimeError("Single-sided contract violation: %d vias, %d non-F.Cu tracks"%(len(vias),len(non_front)))
    if not pcbnew.SaveBoard(BOARD_PATH,board):
        raise RuntimeError("Could not save routed MAINBOARD")
    tracks=len([t for t in board.GetTracks() if t.GetClass()!="PCB_VIA"])
    append_report(
        "Freerouting CLI exit code: %d\n"
        "Imported F.Cu track count: %d; vias: 0; non-F.Cu tracks: 0.\n"
        "Footprint positions/orientations unchanged. Remaining unconnected items are reported by KiCad DRC.\n"
        "Router log: MAINBOARD_FREEROUTING_LOG_R0.1.txt"%(result.returncode,tracks)
    )
    print("MAINBOARD_FREEROUTING_IMPORTED tracks=%d vias=0 exit=%d"%(tracks,result.returncode))

if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        message="NO MAINBOARD ROUTE IMPORTED; original F.Cu board retained. Reason: %s"%exc
        append_report(message)
        print(message)
, "", data, flags=re.MULTILINE)
    if "(layer B.Cu" in data or "(via " in data:
        raise RuntimeError("DSN still contains a B.Cu layer or via declaration")
    if "(layer F.Cu" not in data:
        raise RuntimeError("DSN lost its F.Cu layer declaration")
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)

ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD_PATH=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb")
REPORT_PATH=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt")
DSN_PATH=os.path.join(ROOT,"MAINBOARD_FREEROUTING_INPUT_R0.1.dsn")
SES_PATH=os.path.join(ROOT,"MAINBOARD_FREEROUTING_OUTPUT_R0.1.ses")
LOG_PATH=os.path.join(ROOT,"MAINBOARD_FREEROUTING_LOG_R0.1.txt")
BIN_ROOT=os.environ.get("FREEROUTING_DIR","/opt/freerouting")

def signature(board):
    out={}
    for fp in board.GetFootprints():
        p=fp.GetPosition()
        out[fp.GetReference()]=(pcbnew.ToMM(p.x),pcbnew.ToMM(p.y),round(fp.GetOrientationDegrees(),4))
    return out

def find_router():
    explicit=os.environ.get("FREEROUTING_BIN")
    if explicit and os.path.isfile(explicit):
        return explicit
    found=[]
    for base,_,files in os.walk(BIN_ROOT):
        for name in files:
            full=os.path.join(base,name)
            if name in ("freerouting-cli","freerouting") and os.access(full,os.X_OK):
                found.append(full)
    if len(found)!=1:
        raise RuntimeError("Expected one native Freerouting CLI in %s, found %r"%(BIN_ROOT,found))
    return found[0]

def append_report(message):
    with open(REPORT_PATH,"a",encoding="utf-8") as f:
        f.write("\nMAINBOARD FREEROUTING SINGLE-LAYER PASS R0.1\n")
        f.write(message.rstrip()+"\n")

def main():
    board=pcbnew.LoadBoard(BOARD_PATH)
    if board is None:
        raise RuntimeError("Cannot load MAINBOARD: "+BOARD_PATH)
    # KiCad's native board stack has a two-copper-layer minimum. Restrict
    # the exported DSN to F.Cu so SES cannot contain B.Cu copper objects.
    before=signature(board)
    for path in (DSN_PATH,SES_PATH):
        if os.path.exists(path):
            os.remove(path)
    if not pcbnew.ExportSpecctraDSN(board,DSN_PATH):
        raise RuntimeError("KiCad Specctra DSN export failed for MAINBOARD")
    restrict_dsn_to_front_layer(DSN_PATH)
    command=[
        find_router(),"-de",DSN_PATH,"-do",SES_PATH,
        "--gui.enabled=false",
        "--router.allowed_via_types=false",
        "--router.autorouter.max_passes=60",
        "--router.autorouter.stagnation_pass_limit=12",
        "--router.optimizer.enabled=false",
        "--router.copperToEdgeClearanceUm=500",
        "--feature_flags.offline_mode=true",
        "--usage_and_diagnostic_data.basic_telemetry=false",
    ]
    with open(LOG_PATH,"w",encoding="utf-8") as log:
        log.write("COMMAND: "+" ".join(command)+"\n")
        log.flush()
        result=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,timeout=1500,check=False)
    if not os.path.isfile(SES_PATH) or os.path.getsize(SES_PATH)<100:
        raise RuntimeError("Freerouting produced no usable MAINBOARD SES; see "+LOG_PATH)
    if not pcbnew.ImportSpecctraSES(board,SES_PATH):
        raise RuntimeError("KiCad rejected MAINBOARD SES; original board retained")
    if before!=signature(board):
        raise RuntimeError("Freerouting moved MAINBOARD footprints; refusing to save")
    vias=[t for t in board.GetTracks() if t.GetClass()=="PCB_VIA"]
    non_front=[t for t in board.GetTracks() if t.GetClass()!="PCB_VIA" and t.GetLayer()!=pcbnew.F_Cu]
    if vias or non_front:
        raise RuntimeError("Single-sided contract violation: %d vias, %d non-F.Cu tracks"%(len(vias),len(non_front)))
    if not pcbnew.SaveBoard(BOARD_PATH,board):
        raise RuntimeError("Could not save routed MAINBOARD")
    tracks=len([t for t in board.GetTracks() if t.GetClass()!="PCB_VIA"])
    append_report(
        "Freerouting CLI exit code: %d\n"
        "Imported F.Cu track count: %d; vias: 0; non-F.Cu tracks: 0.\n"
        "Footprint positions/orientations unchanged. Remaining unconnected items are reported by KiCad DRC.\n"
        "Router log: MAINBOARD_FREEROUTING_LOG_R0.1.txt"%(result.returncode,tracks)
    )
    print("MAINBOARD_FREEROUTING_IMPORTED tracks=%d vias=0 exit=%d"%(tracks,result.returncode))

if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        message="NO MAINBOARD ROUTE IMPORTED; original F.Cu board retained. Reason: %s"%exc
        append_report(message)
        print(message)
