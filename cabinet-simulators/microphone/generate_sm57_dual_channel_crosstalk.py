#!/usr/bin/env python3
"""Build dual-SM57 shared-supply crosstalk decks from the validated one-channel TLE2074 deck.

This is a diagnostic shared-rail coupling model. The TI SLOJ114 macro is a
single-amplifier model replicated per channel; it cannot represent internal
quad-package substrate crosstalk. That remains an explicit hardware/model gap.
"""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "SM57_ACTIVE_MFB_TLE2074_TI_SLOJ114_R0.1.cir"
OUT = HERE / "generated_sm57_dual_crosstalk"
OUT.mkdir(exist_ok=True)

text = SOURCE.read_text(encoding="utf-8")
body = text.split(".control", 1)[0]
body = "\n".join(line for line in body.splitlines()
                 if line.strip() and not line.lstrip().startswith("*")
                 and not line.lower().startswith(".include")
                 and not line.lower().startswith(".title"))

NODES = ["MFB1RAW","MFB1BUF","MFB1M","MFB2RAW","MFB2BUF","MFB2M",
         "NORM_NODE","BUFOUT","MICIN","HPIN","SUM1P","SUM1M","SUM1",
         "SUM2P","SUM2M","SUM2","LP_NODE","P1N","P2N","SRC","OUT"]
REFS = ["VSRC","RSRC","C_IN","R_IN","XU1A","R1_P1","R3_P1","C1_P1",
        "C2_P1","R2_P1","XU1B","XU1C","R_DRY_P1","R_GND_P1","R_MFB_N1",
        "R_FB_N1","XU1D","R1_P2","R3_P2","C1_P2","C2_P2","R2_P2","XU2A",
        "XU2B","R_DRY_P2","R_GND_P2","R_MFB_N2","R_FB_N2","XU2C","R_LP",
        "C_LP","R_NORM_SER","R_NORM_SH","XU2D","RLOAD_OUT"]

def make_channel(tag: str, active: bool) -> str:
    # Prefix node names globally, but preserve SPICE element designators.
    # A name beginning with A/B is interpreted as an XSPICE code-model device,
    # so XU1A must become X_A_U1A (not A_XU1A), and VSRC -> V_A_SRC.
    s = body
    for name in sorted(NODES, key=len, reverse=True):
        s = re.sub(r"\\b" + re.escape(name) + r"\\b", tag + "_" + name, s)
    refmap = {}
    for name in REFS:
        refmap[name] = name[0] + "_" + tag + "_" + name[1:]
    out = []
    for line in s.splitlines():
        if not line.strip():
            continue
        t = line.split()
        if t and t[0] in refmap:
            t[0] = refmap[t[0]]
            line = " ".join(t)
        if t and t[0] == refmap.get("VSRC"):
            # The quiet channel has zero AC drive and zero transient excitation.
            if not active:
                line = line.replace("AC 1", "AC 0").replace("SIN(0 100m 1k)", "SIN(0 0 1k)")
        if t and t[0].startswith("X_" + tag + "_"):
            # XSPICE instance names retain X; map the two physical DIP packages
            # to independent supply pins inside this channel.
            ref = t[0]
            package = "1" if ref.endswith(("X_A_U1A","X_A_U1B","X_A_U1C","X_A_U1D",
                                            "X_B_U1A","X_B_U1B","X_B_U1C","X_B_U1D")) else "2"
            t[3] = f"{tag}_PKG{package}P"
            t[4] = f"{tag}_PKG{package}N"
            line = " ".join(t)
        out.append(line)
    return "\\n".join(out)

def package_rails(tag: str) -> str:
    lines = []
    for pkg in (1, 2):
        lines += [
            f"R_{tag}_PKG{pkg}P {tag}_RAILP {tag}_PKG{pkg}P 0.10",
            f"C_{tag}_PKG{pkg}P_HF {tag}_PKG{pkg}P 0 100n",
            f"C_{tag}_PKG{pkg}P_BULK {tag}_PKG{pkg}P 0 10u",
            f"R_{tag}_PKG{pkg}N {tag}_RAILN {tag}_PKG{pkg}N 0.10",
            f"C_{tag}_PKG{pkg}N_HF {tag}_PKG{pkg}N 0 100n",
            f"C_{tag}_PKG{pkg}N_BULK {tag}_PKG{pkg}N 0 10u",
        ]
    lines += [
        f"R_{tag}_RAILP VP_RAIL {tag}_RAILP 0.10",
        f"R_{tag}_RAILN VN_RAIL {tag}_RAILN 0.10",
    ]
    return "\n".join(lines)

for feed_r in (0.10, 0.50, 1.00):
    for active in ("A", "B"):
        a = make_channel("A", active == "A")
        b = make_channel("B", active == "B")
        tag = f"R{int(feed_r*100):03d}_{active}_AGGRESSOR"
        deck = f"""* SM57 dual independent channels — shared rail coupling diagnostic
* Feed resistance per rail: {feed_r:.2f} ohm; local package decoupling: 100 nF + 10 uF.
* One channel is driven at AC=1 V; the other is quiet. This tests rail-mediated coupling only.
* It does NOT model internal quad-package crosstalk or PCB parasitics.
.title SM57 dual-channel shared-supply crosstalk {tag}
.include ../TLE2074_TI_SLOJ114_LEVEL2_R0.1.lib
VPLUS_SRC VP_SRC 0 DC 12
RPLUS_SRC VP_SRC VP_RAIL {feed_r:.3f}
CPLUS_BULK VP_RAIL 0 47u
VMINUS_SRC VN_SRC 0 DC -12
RMINUS_SRC VN_SRC VN_RAIL {feed_r:.3f}
CMINUS_BULK VN_RAIL 0 47u
{package_rails("A")}
{package_rails("B")}
{a}
{b}
.control
set noaskquit
op
ac dec 100 20 20k
meas ac AGGR_1K FIND vdb({'A_OUT' if active == 'A' else 'B_OUT'}) AT=1000
meas ac VICTIM_1K FIND vdb({'B_OUT' if active == 'A' else 'A_OUT'}) AT=1000
meas ac AGGR_5360 FIND vdb({'A_OUT' if active == 'A' else 'B_OUT'}) AT=5360
meas ac VICTIM_5360 FIND vdb({'B_OUT' if active == 'A' else 'A_OUT'}) AT=5360
meas ac AGGR_10513 FIND vdb({'A_OUT' if active == 'A' else 'B_OUT'}) AT=10513
meas ac VICTIM_10513 FIND vdb({'B_OUT' if active == 'A' else 'A_OUT'}) AT=10513
meas ac AGGR_15000 FIND vdb({'A_OUT' if active == 'A' else 'B_OUT'}) AT=15000
meas ac VICTIM_15000 FIND vdb({'B_OUT' if active == 'A' else 'A_OUT'}) AT=15000
.endc
.end
"""
        (OUT / f"sm57_dual_{tag}.cir").write_text(deck, encoding="utf-8")
print(f"Generated 6 dual-channel shared-supply decks in {OUT}")
