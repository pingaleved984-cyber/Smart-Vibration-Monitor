
import serial
import time
import random

print("=" * 50)
print(" SMART VIBRATION MONITORING SYSTEM")
print(" SERIAL RECEIVER - SIMULATION MODE")
print("=" * 50)

print("\nStarting simulated vibration data...\n")

try:
    while True:
        ax = random.uniform(-0.5, 0.5)
        ay = random.uniform(-0.5, 0.5)
        az = random.uniform(0.8, 1.2)

        print(
            f"Ax: {ax:.3f} g | "
            f"Ay: {ay:.3f} g | "
            f"Az: {az:.3f} g",
            flush=True
        )

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nSimulation stopped.")
