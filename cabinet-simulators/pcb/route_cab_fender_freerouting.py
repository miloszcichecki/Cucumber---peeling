#!/usr/bin/env python3
"""All-or-nothing CAB-FENDER routing orchestrator. No pcbnew/SWIG objects live here."""
import os, sys, shutil, subprocess, time, re
ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
REPORT=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt")
LOG=os.path.join(ROOT,"CAB_FENDER_CARD_R07_FREEROUTING_LOG_R0.1.txt")
WORKER=os.path.join(ROOT,"process_cab_fender_domain_worker.py")
MASTER_BACKUP=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_PRE_PARTITIONED.kicad_pcb")
BASELINE=os.path.join(ROOT,"CAB_FENDER_FOOTPRINT_SIGNATURE_R0.1.json")
DOMAINS=("SHARED","TWIN","BASSMAN")
DOMAIN_TIMEOUT=1020
def append_report(message):
    with open(REPORT,"a",encoding="utf-8") as f:
        f.write("\nFREEROUTING ISOLATED DOMAIN ROUTING R0.7\n"+message.rstrip()+"\n")
def remove_domain_backups():
    for name in os.listdir(ROOT):
        if name.startswith("CAB_FENDER_CARD_R07_PLACEMENT_DOMAIN_PRE_") and name.endswith(".kicad_pcb"):
            try: os.remove(os.path.join(ROOT,name))
            except OSError: pass
def restore_original():
    if os.path.isfile(MASTER_BACKUP):
        shutil.copyfile(MASTER_BACKUP,BOARD); os.remove(MASTER_BACKUP)
    if os.path.isfile(BASELINE): os.remove(BASELINE)
    remove_domain_backups()
def run_worker(domain):
    started=time.monotonic()
    try:
        result=subprocess.run([sys.executable,WORKER,domain],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                              text=True,timeout=DOMAIN_TIMEOUT,check=False)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("%s domain worker exceeded %d seconds. %s"%(domain,DOMAIN_TIMEOUT,exc.stdout or ""))
    return result.returncode,result.stdout or "",time.monotonic()-started
def main():
    if not os.path.isfile(BOARD): raise RuntimeError("Missing CAB-FENDER board: "+BOARD)
    if not os.path.isfile(WORKER): raise RuntimeError("Missing isolated domain worker: "+WORKER)
    if os.path.exists(MASTER_BACKUP):
        shutil.copyfile(MASTER_BACKUP,BOARD); os.remove(MASTER_BACKUP)
    if os.path.exists(BASELINE): os.remove(BASELINE)
    remove_domain_backups(); shutil.copyfile(BOARD,MASTER_BACKUP)
    try:
        with open(LOG,"w",encoding="utf-8") as combined:
            combined.write("CAB-FENDER ISOLATED DOMAIN ROUTING R0.7\n")
            combined.write("Fresh pcbnew process per domain; parent process holds no SWIG board object.\n")
            combined.write("Order SHARED -> TWIN -> BASSMAN; power/reference trunks route first, then isolated signal domains. All-or-nothing rollback. F.Cu only; no vias.\n")
            combined.flush()
            for domain in DOMAINS:
                code,out,elapsed=run_worker(domain)
                combined.write("\n=== %s worker (elapsed %.1fs, exit %d) ===\n"%(domain,elapsed,code))
                combined.write(out)
                if out and not out.endswith("\n"): combined.write("\n")
                combined.flush()
                if code!=0 or "DOMAIN_PASS domain=%s"%domain not in out:
                    raise RuntimeError("%s domain worker failed or omitted DOMAIN_PASS (exit %d)"%(domain,code))
            code,out,elapsed=run_worker("VERIFY")
            combined.write("\n=== FINAL VERIFICATION (elapsed %.1fs, exit %d) ===\n"%(elapsed,code))
            combined.write(out)
            if out and not out.endswith("\n"): combined.write("\n")
            combined.flush()
            if code!=0 or "VERIFY_PASS" not in out: raise RuntimeError("Final isolated board verification failed")
            m=re.search(r"F.Cu_tracks=(\d+)",out)
            if not m: raise RuntimeError("Final verification omitted F.Cu track count")
            tracks=int(m.group(1))
        append_report("All domains imported and verified: TWIN, BASSMAN, SHARED. Final F.Cu tracks=%d; vias=0; original footprint signature preserved."%tracks)
        if os.path.exists(MASTER_BACKUP): os.remove(MASTER_BACKUP)
        if os.path.exists(BASELINE): os.remove(BASELINE)
        remove_domain_backups()
        print("CAB_FENDER_PARTITIONED_ROUTING tracks=%d imported_domains=3/3"%tracks)
    except Exception as exc:
        restore_original()
        message="PARTITIONED ROUTING FAILED; original F.Cu board restored. Reason: %s"%exc
        append_report(message); print(message,file=sys.stderr); sys.exit(1)
if __name__=="__main__":
    try: main()
    except Exception as exc:
        if os.path.isfile(MASTER_BACKUP):
            try: restore_original()
            except Exception as rollback_exc: print("FATAL ROLLBACK ERROR: %r"%rollback_exc,file=sys.stderr)
        print("NO PARTITIONED ROUTE RELEASED: %s"%exc,file=sys.stderr); sys.exit(1)
