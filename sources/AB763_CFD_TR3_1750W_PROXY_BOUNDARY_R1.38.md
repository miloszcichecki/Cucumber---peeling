# AB763 TR3 replacement-transformer 1750W proxy — R1.38

**Date:** 2026-12-03  
**Document role:** supplementary 1750W proxy details; the canonical TR3 correction is `sources/AB763_CFD_TR3_125A29A_IMPEDANCE_AND_MODEL_CORRECTION_R1.38.md`. This file does not supersede that record.  
**Factory drawing:** Fender AB763 C-FD identifies TR3 as 125A29A, 100 W-class push-pull output transformer with nominal 4 Ω speaker output. The factory sheet does not publish winding inductance, leakage, DCR or distributed capacitance.  
**Use:** Hammond 1750W is a manufacturer-documented 2,000 Ω CT : 4 Ω, 100 W paper-wound replacement for the Fender 125A29A reference. Its electrical values are a replacement proxy, not original Fender winding measurements.

## 1. Manufacturer data

Hammond's official replacement table lists 1750W for Twin Reverb, Bassman 100, Quad Reverb 100, Showman and Super Six Reverb 100, and identifies similar Fender number 125A29A. The 1750W datasheet gives:
- primary: 2,000 Ω centre-tapped;
- secondary: 4 Ω;
- rating: 100 W, push-pull;
- full-primary DCR Brown–Blue: 22.8 Ω;
- secondary DCR Black–White: 0.410 Ω;
- full-primary open-circuit inductance: 2.50 H at 1 kHz, 1 V;
- primary leakage inductance: 1.31 mH at 1 kHz, 1 V, secondary shorted;
- typical response: 70 Hz–15 kHz, −1 dB reference at 1 kHz; distortion below 1% at 70 Hz.

Primary sources:
- Hammond 1750W datasheet: https://www.hammfg.com/files/parts/pdf/1750W.pdf
- Hammond 1750W product page: https://www.hammfg.com/part/1750w
- Hammond 1750 series replacement table: https://www.hammfg.com/electronics/transformers/classic/1750

## 2. R0.5 model translation

The nominal 2,000:4 impedance ratio fixes the turns ratio:
\[
N=\sqrt{2000/4}=22.3607
\]

With the measured full-primary inductance 2.50 H, the ideal secondary inductance consistent with that ratio is:
\[
L_s=2.50/500=5.00\,\mathrm{mH}
\]

The model uses two equal 0.625 H primary halves (series-aiding full-primary 2.50 H), 11.4 Ω per half as an equal split of the published 22.8 Ω total primary DCR, and 0.410 Ω secondary DCR. The C-FD factory dot convention is retained at the amplifier interface: the coupled-inductor mutual signs are reversed relative to Hammond's standard BRN-dot / BLK-COM-dot drawing when the model nodes are named OUT_HOT (factory speaker hot) and OUT_RETURN (factory return). This is a phase-only adaptation of the replacement proxy; it does not change the 2k:4 impedance ratio or DCR. Primary-to-secondary coupling magnitude is calculated from the published primary short-circuit leakage:
\[
k=0.9997981 (calibrated from the 1 kHz short-secondary network with 0.410 Ω secondary DCR)
\]

The equal split of primary DCR is a modelling convenience; Hammond publishes the full Brown–Blue resistance, not separate half-winding values. The primary-to-secondary coupling coefficient is calibrated in the 1 kHz short-secondary AC network to reproduce the published 1.31 mH primary leakage while retaining the 0.410 Ω secondary DCR and the −0.9999 primary-half mutual coupling. The final calibrated coefficient is recorded in the R0.5 deck and its dedicated open/short tests. The simpler expression sqrt(1−Lleak/Lprimary) is not sufficient here because the shorted secondary has finite DCR and the split-primary mutual coupling is explicit. This remains a first-order coupled-inductor approximation and does not model winding geometry, core loss, frequency-dependent permeability or distributed capacitance.

## 3. Canonical R0.5 decks

- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.5_NORMAL.cir`
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.5_VIBRATO.cir`
- `tests/AB763_NFB_RETURN_RATIO_R0.5.cir`
- `tests/AB763_NFB_RETURN_RATIO_REVERSED_R0.5.cir`

R0.5 replaces the earlier 4.2k:4 engineering ratio in R0.4 with the factory-compatible 2k:4 nominal ratio and a Hammond 1750W parameter proxy. R0.4 is retained unchanged as a historical restore point; its output transformer turns ratio is not the selected Twin Reverb reference.

## 4. Factory phase adaptation and boundary

The Hammond 1750W is a compatible replacement reference, not proof of the exact winding characteristics of every original Fender 125A29A production unit. The factory C-FD TR3 dot/lead mapping takes precedence over the Hammond replacement's default wire-color phase convention; the model therefore adapts mutual-coupling signs at the named speaker-hot interface. No winding capacitance is fabricated. Stability must be checked against the R0.6 Middlebrook return-ratio decks and the R0.5 integrated output stage, then across defensible speaker and transformer corners. A small-signal NFB PASS is not equivalent to full-power stability or hardware validation.
