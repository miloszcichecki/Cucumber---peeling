# TLE2074AIN device and procurement candidate R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Starting checkpoint: R3.32

## Preferred quad-op-amp candidate for the two-profile card

Candidate: **Texas Instruments TLE2074AIN**, four channels, PDIP-14, through-hole.

Why this is the current preferred candidate:
- TI lists TLE2074AIN as ACTIVE / Production, PDIP-14, with the industrial -40°C to +85°C grade available as an orderable variant.
- TI product data lists the TLE2074 family as a 4-channel JFET-input amplifier, 10 MHz typical GBW, 40 V/µs typical slew rate, and a 4.5 V to 38 V total supply range. The proposed ±12 V rails are inside that supply range.
- TI lists the official SLOJ114.ZIP PSpice model for TLE2074/TLE2074A on the product page. This is the model to retrieve and audit; the external archival PARTS 4.03 copy remains a secondary cross-check only.
- PDIP-14 satisfies the preferred THT assembly approach and avoids SOIC-to-DIP adapters.
- Five quad packages provide 20 amplifier channels, matching the current two-profile channel-count estimate (10 Twin + 10 Bassman). Package placement and board fit remain to be verified.

## Poland procurement snapshot

DigiKey Poland currently lists TLE2074AIN as a through-hole 14-PDIP device:
- observed stock: 334 units;
- unit price: 17.57 PLN excluding VAT / 21.61 PLN including VAT;
- five-package estimate: 87.85 PLN excluding VAT / 108.06 PLN including VAT, before shipping.

This is a time-sensitive distributor snapshot, not a purchase reservation. Recheck stock, date code, VAT and shipping at order time.

## Engineering cautions

- The TI datasheet electrical-characteristic tables are primarily specified at ±5 V and ±15 V. ±12 V is within the allowed supply range, but output swing, common-mode range, bias, noise, supply current and stability must be checked against the actual circuit conditions rather than inferred from the headline specifications.
- TI's product page gives typical input common-mode headroom of 3.1 V from the negative rail, 0 V from the positive rail, and typical output swing headroom of 0.8 V / 0.9 V from the rails. These are screening values, not guaranteed ±12 V loaded limits.
- Do not use the archived PARTS 4.03 model's implausible 10.5 Vpk linear output result as a headroom guarantee.
- The official SLOJ114 model has been confirmed as published by TI, but it has not yet been downloaded, inspected, or run in ngspice. The new workflow `.github/workflows/tle2074-ti-official-model-audit.yml` attempts to retrieve and inspect that archive; its run result is not yet recorded here.
- The device candidate is NOT yet released as a production selection. Validate the official model, ±12 V operation, complete Twin full-band response, output load, phase margin, transient behavior, offset accumulation, noise/distortion and temperature corners first.

## Disposition

Preferred procurement candidate for the next Twin device-validation gate: **TLE2074AIN (PDIP-14, THT)**.

Status: candidate only; no BOM freeze, no PCB release, no hardware sign-off.
