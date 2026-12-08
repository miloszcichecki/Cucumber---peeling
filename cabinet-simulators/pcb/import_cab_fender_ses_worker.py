#!/usr/bin/env python3
"""Import one CAB-FENDER SES in an isolated pcbnew process.

The parent process verifies the saved board after this worker exits. The backup
is deliberately retained on success until that parent-process verification ends.
"""
import os
import sys
import shutil
import traceback
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD_PATH=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")

def main():
    if len(sys.argv)!=3:
        raise RuntimeError("usage: import_cab_fender_ses_worker.py DOMAIN SES_PATH")
    domain=sys.argv[1]
    ses=os.path.abspath(sys.argv[2])
    if not os.path.isfile(ses) or os.path.getsize(ses)<100:
        raise RuntimeError("Missing or unusable SES: "+ses)
    backup=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_PRE_%s.kicad_pcb"%domain)
    board=pcbnew.LoadBoard(BOARD_PATH)
    if board is None:
        raise RuntimeError("Worker could not load input board")
    if not pcbnew.SaveBoard(backup,board):
        raise RuntimeError("Worker could not create rollback backup")
    try:
        if not pcbnew.ImportSpecctraSES(board,ses):
            raise RuntimeError("KiCad rejected SES")
        if not pcbnew.SaveBoard(BOARD_PATH,board):
            raise RuntimeError("KiCad could not save board after SES import")
        print("SES_IMPORT_PASS domain=%s; saved board; rollback backup retained for parent verification"%domain)
    except Exception as exc:
        try:
            shutil.copyfile(backup,BOARD_PATH)
        except Exception as restore_exc:
            raise RuntimeError("Import failed: %r; rollback failed: %r\n%s"%(exc,restore_exc,traceback.format_exc()))
        raise RuntimeError("SES import failed in isolated process for %s: %r\n%s"%(domain,exc,traceback.format_exc()))

if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        print("SES_IMPORT_FAIL: %s"%exc,file=sys.stderr)
        sys.exit(1)
