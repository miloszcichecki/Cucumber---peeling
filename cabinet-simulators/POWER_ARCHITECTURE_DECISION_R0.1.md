# CAB FENDER — power architecture decision R0.1

**Status: provisional design basis, not a released power-supply circuit.**

## 1. User decision captured

- Bench testing may use an external plug-pack rated 12 V.
- Final product is intended to contain its own power supply.
- Preferred final analogue rails are +12 V / 0 V / −12 V.
- The two cabinet-simulator channels remain independent; supply and ground may be shared.
- Do not freeze the power supply or op-amp choice until the actual adapter type and full signal/headroom requirements have been tested.

## 2. Important distinction: 12 V DC is not ±12 V

A single 12 V DC wall adapter provides one 12 V rail and its return. A passive midpoint divider can create a virtual 0 V reference, giving approximately +6 V / 0 V / −6 V relative to that midpoint, but it cannot create ±12 V.

For bench tests, a buffered midpoint at ±6 V is a useful low-voltage functional test supply if:
- all signal inputs and outputs are AC-coupled or correctly biased to the midpoint;
- the virtual ground buffer can source and sink the circuit's total current;
- the op-amp minimum total supply and input/output common-mode limits are respected;
- the circuit's expected signal level is reduced to preserve headroom.

This is not equivalent to ±12 V operation and does not validate ±12 V headroom.

## 3. Practical bench supply choices

Preferred order:
1. A proper dual-output bench supply set to +12 V / 0 V / −12 V, with current limits.
2. Two genuinely isolated 12 V DC adapters connected in series, with their junction used as 0 V, after verifying with a meter that both outputs are floating/isolated and neither output is earth-referenced or internally commoned. Do not assume arbitrary plug-packs can safely be series-connected.
3. One 12 V DC adapter plus a suitably rated, low-noise inverting DC/DC converter to generate −12 V, with filtering and local decoupling. This needs switching-noise verification before audio measurements.
4. One 12 V DC adapter with a buffered midpoint for initial ±6 V low-level functional tests only.

A single 12 V AC adapter is a different supply type and must not be connected as if it were 12 V DC. A final transformer supply needs a secondary arrangement that provides enough voltage headroom to regulate both ±12 V rails under load; a single 12 VAC winding alone does not guarantee regulated ±12 V rails.

## 4. Preferred final integrated supply architecture

Provisional target:
- Input: isolated low-voltage AC transformer secondary with two equal secondary windings or a centre-tapped secondary sized for the required load.
- Rectification: full-wave rectification arranged to create positive and negative raw rails.
- Reservoir capacitors: separate positive and negative reservoirs, with discharge and inrush provisions as needed.
- Regulation: +12 V and −12 V regulated rails, with 0 V as the electrical midpoint.
- Protection: input fuse, secondary protection, reverse/overvoltage protection where appropriate, and thermal/current sizing.
- Audio decoupling: local 100 nF ceramic plus bulk electrolytic at each op-amp supply pin pair; separate quiet analogue return routing from rectifier charging currents.
- Layout: keep rectifier, reservoir charging loops and any switching converter away from high-impedance audio nodes and input jacks.

The mains-side design must be enclosed, fused, strain-relieved and compliant with applicable electrical safety requirements. Do not prototype exposed mains circuitry on a breadboard. A certified isolated external AC adapter feeding a low-voltage onboard converter is a safer alternative if the enclosure is not designed for mains wiring.

## 5. Op-amp compatibility gate

The current low-frequency SPICE deck uses ideal voltage-controlled sources. It does not prove that the selected real op-amp will work on either ±6 V or ±12 V.

### OPA1656 candidate check against TI datasheet Rev. C

OPA1656 is a credible candidate for the analogue filter stages, subject to macromodel and circuit-level verification:
- total supply range: 4.5–36 V, equivalent to ±2.25 to ±18 V for symmetrical rails;
- typical quiescent current: 3.9 mA per amplifier channel;
- typical GBW: 53 MHz;
- typical slew rate: 24 V/µs;
- rail-to-rail output; TI specifies output swing within 250 mV of the rails with a 2 kΩ load;
- input common-mode range is **not** rail-to-rail: from V− to approximately V+ − 2.25 V.

Thus ±6 V and ±12 V are both within its supply range. On ±6 V, signal headroom is reduced but the low-frequency filter blocks can be functionally tested at reduced input level. On ±12 V, the input common-mode and output swing still need to be checked against the actual bias, signal amplitude and load.

Manufacturer sources:
- https://www.ti.com/product/OPA1656
- https://www.ti.com/lit/ds/symlink/opa1656.pdf

The OPA1656 remains a **candidate**, not a locked BOM choice.

Before choosing the device, verify from the manufacturer's current datasheet and macromodel:
- allowed total supply range;
- input common-mode range at the intended bias and signal swing;
- output swing under the actual load;
- gain-bandwidth and slew rate;
- input noise and distortion at the relevant source impedance;
- output drive and capacitive-load stability;
- macromodel support for the proposed rails and common-mode conditions.

±12 V is a sensible provisional target for headroom, but the actual input/output levels and all analogue blocks must be checked before release.

## 6. Next work

1. Keep ±12 V / 0 V / −12 V as the provisional final rail target.
2. Add selectable ±6 V and ±12 V test cases to the SPICE test bench once a real op-amp model is selected.
3. Test the actual 12 V adapter's type (DC or AC), polarity and rated current before selecting a bench conversion method.
4. Calculate the full-board current budget after the number of amplifier channels and output stages are frozen.
5. Design the integrated isolated low-voltage supply only after the load budget, transformer secondary and thermal requirements are known.

No supply BOM, mains schematic or PCB power section is released by this decision.
