# Notched retainer — four-slot interface gauge R0.1

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Date: 2026-12-08

## Purpose

This is the first editable CAD file for the common notched aluminium card retainer. It is deliberately a **100 mm four-slot interface coupon**, not the final cross-rack bar. It lets us validate slot pitch, card engagement and the working cross-section before assigning the full rack span and end brackets.

## Geometry used

- Bar cross-section: 5 mm thickness × approximately 30 mm width.
- Working orientation for this CAD: 5 mm in vertical Z; 30 mm in front-to-back Y; bar length in rack-width X.
- Four card-plane centre lines at 26.6 mm pitch.
- Derived first-to-fourth centre-line span: 79.8 mm.
- Coupon length: 100.0 mm.
- Slot centre coordinates from coupon left edge: 10.1, 36.7, 63.3, 89.9 mm.
- Daughtercard nominal laminate thickness: 1.6 mm.
- Initial slot width: 2.0 mm = 1.6 mm laminate + 0.4 mm total clearance (0.2 mm per side).
- Initial slot engagement depth: 15 mm from one long edge into the 30 mm width.

## What is derived and what is provisional

**Derived from the existing board geometry:** four slot centres at 26.6 mm pitch and 79.8 mm total span. The card thickness is 1.6 mm in the current PCB design.

**Prototype-only values:** 2.0 mm slot width and 15 mm engagement depth. These are adjustable in the SCAD source and must be checked against the real card laminate, edge finish, manufacturing method and desired lateral restraint. They are not approved production dimensions.

**Still open:** full retainer length between chassis side supports; position of the bar in chassis Y; end-support shape and fastening; exact notch orientation/profile; final vertical cover clearance; actual chassis internal width; actual 805 connector seating datum.

## Mechanical logic

The notch pattern follows the four card planes on MAINBOARD:
- MAINBOARD socket centres X = 24.0, 50.6, 77.2, 103.8 mm.
- Pitch = 26.6 mm.
- The coupon uses a local datum at the first card centre and symmetric 10.1 mm end margins.

The full-width bar must use the same pitch but must have its absolute first-slot offset established from the chassis and MAINBOARD placement. Do not copy the coupon's 100 mm length or 10.1 mm end margins into the rack assembly.

## Files

- `NOTCHED_RETAINER_4SLOT_INTERFACE_GAUGE_R0.1.scad` — editable OpenSCAD source.
- This document — dimensions, derivation and release limits.

## Validation status

- CAD source authored: yes.
- Slot pitch arithmetic checked: yes.
- OpenSCAD render / mesh export: not run in this environment.
- Physical card fit: not checked.
- Full-width rack bar: not designed.
- End supports / mounting: not designed.
- 2U full assembly clearance: not passed.
- Fabrication release: **NOT AUTHORIZED**.
