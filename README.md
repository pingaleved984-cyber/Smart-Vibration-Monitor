# Smart Vibration Measurement & Machine Condition Monitoring

A low-cost condition-monitoring system for rotating machinery. It uses an **MPU6050 MEMS accelerometer**, an **Arduino Nano** and **Python signal processing**. Three-axis acceleration is sampled at **100 Hz** and streamed to a PC. The PC computes the **RMS vibration level** and a **1024-point FFT**, which shows the dominant vibration frequency on each axis.

![Hardware setup](docs/images/hardware_setup.jpg)

## Highlights

- Complete acquisition chain: MPU6050 → Arduino Nano (I²C) → USB serial at 115200 baud → Python.
- Firmware samples at a fixed 100 Hz using a `micros()` timer, with an on-sensor low-pass filter and ±2 g range.
- RMS vibration magnitude per axis, after removing gravity and the DC offset.
- Hann-windowed 1024-point FFT. The frequency resolution is about **0.0977 Hz**.
- Live RMS plot that updates in real time.
- Tested on a DC motor (about 2000 RPM) in three conditions: **motor ON, motor OFF, motor disconnected**.
- Written up as an IEEE-format paper: [`SMART_VIBRATION_MEASUREMENT_AND_MACHINE_CONDITION_MONITORING_SYSTEM.pdf`](SMART_VIBRATION_MEASUREMENT_AND_MACHINE_CONDITION_MONITORING_SYSTEM.pdf)

## System architecture

```mermaid
flowchart LR
    M[DC motor<br/>vibration source] -.vibration.-> S[MPU6050<br/>3-axis MEMS accelerometer]
    S -- I²C --> A[Arduino Nano<br/>ATmega328P, 100 Hz]
    A -- USB serial 115200 baud --> P[Python<br/>PySerial + NumPy]
    P --> R[RMS vibration level]
    P --> F[FFT spectrum<br/>dominant frequency]
    R --> V[Live plots<br/>Matplotlib]
    F --> V
    A -- D5/D6 --> D[L9110S motor driver]
    D --> M
```

## Hardware

| Component | Function |
| --- | --- |
| Arduino Nano (ATmega328P) | Reads the sensor, drives the motor driver, streams data |
| MPU6050 (GY-521) | 3-axis acceleration over I²C |
| L9110S dual H-bridge | Drives the DC motor |
| 3 V DC motor (~2000 RPM) | Vibration source under test |
| 2 × AA cells | Separate 3 V supply for the motor |
| Breadboard, jumper wires, USB cable | Wiring, power and serial link |

**Connections**

| From | To |
| --- | --- |
| MPU6050 VCC / GND | Nano 3.3 V / GND |
| MPU6050 SDA / SCL | Nano A4 / A5 (hardware I²C) |
| L9110S A-1A / A-1B | Nano D5 / D6 |
| Motor | L9110S motor-A output |
| Grounds | Common ground between the Nano and the driver |

## Signal processing

- **RMS** of each axis over a block of N samples, after subtracting the block mean (this removes gravity): `x_rms = sqrt(mean(x²))`.
- **FFT:** a 1024-sample block, mean removed, multiplied by a Hann window, then a single-sided amplitude spectrum. The sampling rate is estimated from the Arduino timestamps.
- **Dominant frequency:** the highest spectral peak above 0 Hz on each axis.

## Results

| Condition | X-axis (Hz) | Y-axis (Hz) | Z-axis (Hz) |
| --- | ---: | ---: | ---: |
| Motor ON | 23.83 | **33.50** | 11.72 |
| Motor OFF | 10.84 | 10.84 | 10.84 |
| Motor disconnected | 0.39 | 0.10 | 4.59 |

| Motor ON | Motor OFF |
| --- | --- |
| ![FFT motor on](docs/images/fft_motor_on.png) | ![FFT motor off](docs/images/fft_motor_off.png) |

- With the motor running, the X- and Z-axis spectral amplitudes were **about 0.01 g**, roughly **an order of magnitude higher** than with the motor off. The system clearly detects machine vibration.
- The Y-axis dominant frequency of **33.50 Hz** is close to the motor's theoretical rotation frequency (2000 RPM ÷ 60 = **33.33 Hz**). However, the spectrum shows no distinct peak there, so this match is treated as **inconclusive**, not as proof.

## Limitations

- The MPU6050 is a consumer-grade sensor, with more noise and less bandwidth than industrial piezoelectric accelerometers.
- The sensor is not rigidly mounted to the motor, so some peaks may come from the breadboard and table rather than the motor itself.
- A single dominant frequency is not enough to diagnose a specific fault, and the system has not been checked against a calibrated reference.

This project is an educational, low-cost demonstrator of the measurement principle, not an industrial instrument.

## Repository structure

```text
Smart-Vibration-Monitor/
├── src/main.cpp                    # Arduino firmware: 100 Hz MPU6050 sampling + motor drive
├── platformio.ini                  # PlatformIO build settings (Arduino Nano)
├── python/
│   ├── live_vibration.py           # Live RMS plot from the serial stream
│   ├── fft_analysis.py             # Captures 1024 samples and plots the FFT spectrum
│   ├── rms_analysis.py             # RMS method demo (simulated data)
│   ├── vibration_analysis.py       # Signal processing basics (simulated data)
│   └── vibration_visualization.py  # FFT method demo (simulated data)
├── docs/images/                    # Setup photo and result graphs
└── SMART_VIBRATION_..._SYSTEM.pdf  # Full paper
```

## How to run

1. **Firmware:** open the folder in VS Code with PlatformIO, set `upload_port` in `platformio.ini` (for example `COM4`), then **Upload**.
2. **Python:**
   ```bash
   pip install pyserial numpy matplotlib
   python python/live_vibration.py   # live RMS
   python python/fft_analysis.py     # FFT and dominant frequencies
   ```
   Set `PORT` at the top of each script to your Arduino's COM port.

## Future work

- Independent speed measurement (tachometer) and anti-aliasing filtering to confirm where peaks come from.
- Validation against a calibrated reference accelerometer.
- Wireless IoT data transmission with cloud logging.
- Machine-learning anomaly detection and automated fault classification.

## Author

**Ved Pingale**, Instrumentation and Control Engineering, Vishwakarma Institute of Technology (VIT), Pune.
