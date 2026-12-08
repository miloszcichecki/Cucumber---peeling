// CABINET SIMULATOR — NOTCHED RETAINER INTERFACE GAUGE
// Draft R0.1 — 2026-12-08
// Units: mm
//
// This is a 100 mm long four-slot TEST COUPON, NOT the final full-width rack bar.
// It validates the derived 26.6 mm card-plane pitch and a provisional notch shape.
// Working orientation: bar length X across rack; 30 mm width Y front-to-back;
// 5 mm thickness Z vertical. Verify this orientation in the physical assembly.
//
// IMPORTANT: notch width and engagement depth are editable prototype values.
// Do not manufacture the full-length aluminium retainer from this coupon alone.

$fn = 48;

coupon_length = 100.0;
bar_width_y = 30.0;
bar_thickness_z = 5.0;

card_thickness_nominal = 1.6;
notch_clearance_total = 0.4;
notch_width_x = card_thickness_nominal + notch_clearance_total; // 2.0 mm draft
notch_depth_y = 15.0; // provisional engagement from front edge; validate physically

slot_pitch_x = 26.6;
slot_count = 4;
end_margin_x = (coupon_length - (slot_count - 1) * slot_pitch_x) / 2;

assert(coupon_length >= (slot_count - 1) * slot_pitch_x,
       "Coupon is too short for four slots at 26.6 mm pitch");
assert(notch_depth_y > 0 && notch_depth_y < bar_width_y,
       "Notch depth must be positive and less than the 30 mm bar width");
assert(notch_width_x > card_thickness_nominal,
       "Notch must have positive clearance over nominal PCB thickness");

module retainer_coupon() {
    difference() {
        cube([coupon_length, bar_width_y, bar_thickness_z], center=false);

        for (i = [0 : slot_count - 1]) {
            translate([
                end_margin_x + i * slot_pitch_x - notch_width_x/2,
                0,
                -0.1
            ])
                cube([notch_width_x, notch_depth_y, bar_thickness_z + 0.2],
                     center=false);
        }
    }
}

retainer_coupon();

// Derived slot centre coordinates from coupon left edge:
// 10.1, 36.7, 63.3, 89.9 mm.
// Slot centre pitch = 26.6 mm; first-to-fourth span = 79.8 mm.
