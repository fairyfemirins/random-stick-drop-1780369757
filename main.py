#!/usr/bin/env python3
"""
Random Stick Drop Contraption

Hardware:
- Raspberry Pi Pico (or Arduino)
- SG90 Servo Motor
- 3D-printed frame (optional)

Behavior:
- At random intervals (15min-1hr), the servo rotates to drop a stick.
- After 2 seconds, the servo retracts to the starting position.
"""

import time
import random
from machine import Pin, PWM

# Servo setup
SERVO_PIN = 15  # GPIO15
pwm = PWM(Pin(SERVO_PIN))
pwm.freq(50)  # 50Hz for SG90

# Servo angles (adjust for your setup)
RETRACTED_POS = 45  # Stick upright
DROPPED_POS = 90    # Stick dropped


def set_servo_angle(angle):
    """Set servo angle (0-180 degrees)."""
    duty = int(2000 + (angle / 180) * 6000)  # Map angle to duty cycle
    pwm.duty_u16(duty)


def drop_stick():
    """Drop and retract the stick."""
    set_servo_angle(DROPPED_POS)
    time.sleep(2)  # Stick stays dropped for 2 seconds
    set_servo_angle(RETRACTED_POS)


def main():
    """Main loop: random intervals between 15min and 1hr."""
    set_servo_angle(RETRACTED_POS)  # Initialize position
    while True:
        interval = random.randint(15 * 60, 60 * 60)  # 15min-1hr in seconds
        time.sleep(interval)
        drop_stick()


if __name__ == "__main__":
    main()