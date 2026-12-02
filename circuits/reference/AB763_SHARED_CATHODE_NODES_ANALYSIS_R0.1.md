> **Scope/status notice (2026-12-02): PARTIAL SHARED-NODE ANALYSIS — NOT A COMPLETE FACTORY MODEL.** The [A]/[E] calculations are local loading/bias observations. They do not authorize deleting Normal-channel or reverb triodes from the canonical reference. The complete reference must retain the original connected stages; companion-triode or deletion variants belong only in later, explicitly reduced product studies.

# Shared cathode nodes [A] and [E] — scope-preserving analysis note R0.1

**Status:** engineering analysis / modelling decision proposal. Not a frozen schematic decision and not a SPICE validation result.

## 1. Why these nodes matter

The factory AB763 Twin drawing uses two cathode networks shared by two triode sections:

- **[A]:** Normal-channel second gain stage and V2B Vibrato-channel second gain stage share one 820 Ω resistor with a 25 µF bypass capacitor.
- **[E]:** reverb-recovery triode and dry mix-driver triode share one 820 Ω resistor with a 25 µF bypass capacitor.

The project intentionally excludes the Normal audio channel and the reverb module, but cannot simply delete the associated triode half if doing so changes the retained stage's DC operating point or the shared cathode node.

## 2. Factory DC anchors

The factory schematic is annotated with approximately +2.0 V cathode voltage references in the relevant preamp sections. Its printed voltages are measured to ground and carry the factory ±20% convention.

At a nominal 820 Ω shared cathode resistor, a +2.0 V node corresponds to a total shared cathode current:

\[
I_{K,total}=\frac{2.0\ V}{820\ \Omega}=2.439\ mA
\]

This is the **combined** DC current of both triodes connected to that shared node. It is not valid to assign the entire 2.439 mA to the retained triode unless the circuit is intentionally changed and requalified.

For [E], an independent AB763 Twin transcription reports the shared recovery/mix-driver cathode node at +2.0 V factory and +2.2 V in its own model. That is a useful independent cross-check, not a substitute for our own model validation. The corresponding source notes also explicitly identify [A] as the shared cathode node for the two channel second stages.

## 3. What happens if one triode is simply deleted

If one half is removed while the original 820 Ω / 25 µF network is left unchanged:

- the cathode resistor sees less DC current;
- the cathode voltage falls from its original two-triode operating point;
- the retained triode's grid-to-cathode bias changes;
- its plate current, plate voltage, gain, headroom and distortion change;
- the shared bypass capacitor still provides AC bypass, but it does not restore the missing DC current.

Therefore, removing the V1B Normal-channel companion while retaining V2B as the Vibrato signal stage on the original 820 Ω / 25 µF network changes the retained stage's bias. Likewise, removing V4A reverb recovery while retaining V4B as the dry mix-driver changes its bias. Neither deletion is electrically neutral.

## 4. Scope-preserving modelling options

### Option A — retain the companion triode as a non-signal bias companion (preferred candidate for evaluation)

Keep the actual companion triode, its plate load and its shared cathode connection, but remove its excluded signal path. Give its grid the correct original DC return and a defined AC reference/source impedance derived from the factory network. Do not feed it an invented guitar/reverb signal.

- [A]: retain the Normal-channel second-stage triode only as a companion load; its upstream Normal audio chain and its output/mixer branch remain excluded.
- [E]: retain the reverb-recovery triode only as a companion load; tank/reverb signal generation and wet mixing remain excluded.

This preserves the real tube's DC loading on the shared cathode node more faithfully than a resistor-only dummy. It still requires checking the companion triode's grid return, plate load and any remaining coupling branches against the factory drawing. The companion's AC termination must be documented and sensitivity-tested.

### Option B — use a calibrated DC current sink/source equivalent

Replace the omitted triode's quiescent cathode-current contribution with a behavioural DC element calibrated to the original operating point. This can preserve the cathode voltage, but it does not reproduce the companion triode's incremental conductance, capacitances, plate loading, noise or dynamic response. It is a diagnostic abstraction only, not the preferred reference model.

### Option C — change the shared cathode resistor

Do not use this as the default. Selecting a new resistor to recover +2.0 V with one triode changes the factory circuit and the operating point. Any such value would need to be treated as a separately labelled dry-only adaptation, not as the original AB763 reference.

## 5. Proposed test matrix before choosing

For both [A] and [E], construct and compare three explicitly labelled variants:

1. **Factory two-triode baseline:** both original triodes present, original shared 820 Ω / 25 µF network and all original associated plate/grid branches. This is the electrical reference for the shared node, even though the full Normal/reverb audio path is outside project scope.
2. **Companion-triode variant:** retained signal-path triode plus companion triode with its signal input AC-referenced through a source impedance grounded in the original circuit. Preserve its actual plate load and shared cathode connection.
3. **Naive deletion diagnostic only:** retained triode alone on 820 Ω / 25 µF, used to quantify how much the operating point changes. Never use this as the reference without explicit approval.

Record at minimum: shared cathode voltage, each triode's plate voltage and current, grid-to-cathode voltage, shared resistor current, AC gain/phase of the retained stage, and response to component/tube-model corners.

For [E], additionally test the effect of disconnecting the recovery plate's reverb-only AC coupling network. For [A], test the Normal companion's grid-source impedance at representative volume-control settings, while keeping its external audio output disconnected from the Vibrato mix node.

## 6. Open source-tracing requirements

Before any of the variants can be built, trace directly from the factory C-FD drawing:

- exact 7025 socket identity and triode half for V1B (Normal), V2B (Vibrato), V4A (reverb recovery) and V4B (dry mix driver);
- exact grid-return path and source impedance for V1B and V4A;
- exact plate-load rail and plate coupling network for each companion triode;
- exact [A]/[E] resistor and bypass-capacitor endpoints;
- whether any branch that appears to be reverb-only or Normal-only still contributes passive loading to the retained dry route.

The generic pin basing and provisional V1–V10 stage map are recorded in `AB763_TUBE_SOCKET_PINOUTS_R0.1.md`. Do not assign net names from the stage labels alone; use physical pins.

## 7. Decision status

- [x] Shared-node topology identified from the factory drawing and independent cross-check.
- [x] Tube designators normalized: V1B = Normal-channel companion at [A], V2B = retained Vibrato second stage, V4A = reverb-recovery companion at [E], V4B = retained dry mix-driver.
- [x] Nominal combined current arithmetic recorded for an 820 Ω node at 2.0 V.
- [x] Risk of naive triode deletion documented.
- [ ] Factory grid/plate endpoints traced for all four companion/retained triodes.
- [ ] Factory two-triode DC baseline reproduced with qualified tube models.
- [ ] Companion-triode variant compared against factory baseline.
- [ ] [A] and [E] modelling decisions approved and documented.
- [ ] No netlist freeze until both nodes are resolved.

## Sources

- Fender Twin Reverb AB763 C-FD factory schematic and matching layout: https://img1.wsimg.com/blobby/go/1ea1afec-65fc-4884-8a57-feba2037cbeb/downloads/Fender-Twin-Reverb-AB763-Schematic.pdf
- Independent AB763 Twin transcription and shared-node/DC cross-check: https://circuitcodex.com/amps/ab763-twin/
- Matching factory layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

**Authority rule:** factory C-FD remains the source of truth. Secondary sources are cross-checks only. No option in this note is declared validated until it is implemented and tested.
