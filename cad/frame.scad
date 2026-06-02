/*
 * Stick Drop Frame (STL compatible)
 *
 * Print with PLA, 20% infill.
 * Supports: None required.
 */

module servo_mount() {
  difference() {
    cube([40, 20, 10]);
    translate([5, 5, -1]) cube([30, 10, 12]);  // Servo cutout
  }
}

module stick_holder() {
  translate([0, 0, 10]) {
    cube([5, 50, 5]);  // Stick slot
  }
}

translate([0, 0, 0]) servo_mount();
translate([15, 20, 0]) stick_holder();