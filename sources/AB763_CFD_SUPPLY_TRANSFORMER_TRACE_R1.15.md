# AB763 C-FD supply and transformer trace — R1.15

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Primary source:** Fender Twin Reverb AB763 C-FD schematic  
https://el34world.com/charts/Schematics/files/fender/Fender_TWIN_REVERB_AB763.pdf

## 1. Transformer identities visible on the C-FD sheet

The schematic has a boxed transformer list explicitly headed **“ON EXPORT MODEL”**. It lists:

| Designator | Part number shown in export-model box | Interpretation |
|---|---|---|
| TR1 | 125P34X / 125P34A | Power-transformer export-model variants |
| TR2 | 125C1A | Supply choke / TR2 |
| TR3 | 125A29A | Output transformer |
| TR4 | 125A20B | Reverb transformer |

**Important provenance qualification:** these part numbers are printed under the “ON EXPORT MODEL” heading. They are valid identifiers for the listed export-model configuration, but this box alone does not establish that every domestic AB763 used the same part numbers. Preserve the part numbers with that source qualifier; do not silently generalize them to all production runs or voltage markets. The factory C-FD topology remains the authority, and any alternate transformer is a separately labelled variant.

## 2. Main B+ supply observations

The C-FD schematic shows:

- TR1 power transformer and HT secondary marked 340 VAC on each side of the centre connection;
- two rectifier branches;
- standby switching between the rectifier network and the main reservoir/B+ distribution;
- two 70 µF / 350 V reservoir sections in series, each shunted by a 220 kΩ / 1 W equalising resistor;
- downstream 20 µF / 525 V filter sections;
- TR2 in the post-reservoir supply path;
- visible supply voltage annotations including +460 V, +458 V and +410 V;
- visible supply/dropper resistor markings 4.7 kΩ and 1 kΩ.

The layout drawing independently labels the six main rectifier diodes as 1N4007 (six devices). The C-FD schematic image itself draws the six diode symbols but does not print a clear diode part number next to every symbol. Record the 1N4007 identification as a layout annotation, not as a guaranteed semiconductor lot/model.

## 3. Supply rail transcription — deliberately conservative

| Supply feature | Current source-backed statement | Still open |
|---|---|---|
| Main reservoir / OT CT feed | Reservoir pair feeds output transformer primary centre-tap supply; approximately +460 V annotation is shown in this region | Exact terminal-by-terminal net and loaded value |
| Post-choke / screen supply | TR2 is in the post-reservoir supply path; approximately +458 V annotation appears in the output/screen region | Exact TR2 winding endpoints and every screen-rail branch |
| Downstream filter/dropper network | Three 20 µF / 525 V filter sections; 4.7 kΩ and 1 kΩ resistors shown | Exact assignment of each resistor/capacitor to B/C/D nodes |
| Preamp/reverb supply | Approximately +410 V annotation shown at a downstream supply region | Exact tube plate-node distribution and dropper endpoints |
| Bias supply | Separate negative supply with approximately −52 V annotation | Bias winding terminal, diode polarity, filter and adjustment endpoints |
| Heater supply | 6.3 V feed explicitly marked to all heaters and pilot light | Winding centre reference and every socket terminal |

The lettered rail labels and their exact component endpoints must be transcribed from the drawing before a canonical SPICE netlist is assembled. This document intentionally does not invent an A/B/C/D mapping from the voltage annotations alone.

## 4. Rectifier and heater source notes

- The six main rectifier devices are laid out as two strings of three.
- The layout text identifies six 1N4007 devices for the main HT rectifier.
- The separate bias rectifier is a distinct circuit element and must not be conflated with the six-device HT bridge arrangement.
- The heater feed is marked “TO ALL 6.3V HEATERS & PILOT LIGHT”.
- Layout wire colours and physical routing are useful corroboration, but electrical pin-to-net connectivity must be closed from the schematic and socket wiring.

## 5. Open engineering items

1. Confirm domestic versus export transformer part numbers from a matching domestic C-FD/service-document revision.
2. Transcribe TR1 primary, HT, bias and heater winding terminals individually.
3. Confirm each 1N4007 anode/cathode and the exact standby switch poles/throws.
4. Trace the two reservoir capacitors and both equalising resistors terminal by terminal.
5. Trace TR2 choke terminals and every filter/dropper connection, preserving the 20 µF / 525 V sections.
6. Close all supply rails to the exact plate/screen nodes of V1–V10.
7. Keep transformer winding resistance, turns ratio, leakage, magnetising inductance and saturation as model-data tasks; part numbers alone do not provide these parameters.

## 6. Status

- Transformer designator list and export-model qualifier: **SOURCE-TRACE PASS**.
- HT secondary, six-device rectifier, standby and reservoir topology: **SOURCE-TRACE PASS** at block level.
- Main rectifier layout annotation 1N4007 × 6: **SOURCE-TRACE PASS** as a layout annotation.
- 4.7 kΩ / 1 kΩ and 20 µF / 525 V downstream filter components: **SOURCE-TRACE PASS** at value/count level.
- Exact A/B/C/D connectivity and TR2/filter endpoints: **OPEN**.
- Domestic transformer part-number confirmation: **OPEN**.
- Complete PSU netlist and SPICE validation: **NOT RUN**.
