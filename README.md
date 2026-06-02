# Random Stick Drop Contraption

A physical automation project that drops a stick at random intervals (15min–1hr) and retracts it automatically.

## Features
- **Random Intervals:** Configurable range (default: 15min–1hr).
- **Hardware Agnostic:** Works with Raspberry Pi Pico, Arduino, or any microcontroller supporting PWM.
- **3D-Printable Frame:** Optional enclosure for easy assembly.

## Hardware Setup
See [README.md](README.md) for wiring and assembly instructions.

## Software Setup
1. Flash MicroPython to your Raspberry Pi Pico:
   ```bash
   # Download MicroPython firmware from https://micropython.org/download/RPI_PICO/
   # Flash using `dd` or Raspberry Pi Imager
   ```
2. Copy `main.py` to the Pico:
   ```bash
   cp main.py /media/<USER>/RPI-RP2/
   ```
3. Reset the Pico to start the script.

## Configuration
Edit `main.py` to adjust:
- `SERVO_PIN`: GPIO pin connected to the servo.
- `RETRACTED_POS`/`DROPPED_POS`: Servo angles for your setup.
- `interval`: Random range (in seconds).

## License
MIT License. See [LICENSE](LICENSE) for details.