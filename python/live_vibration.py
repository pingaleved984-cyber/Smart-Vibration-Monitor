
import serial
import time
import matplotlib.pyplot as plt
from collections import deque

PORT = "COM3"
BAUD_RATE = 115200
MAX_POINTS = 100

timestamps = deque(maxlen=MAX_POINTS)
rms_x_data = deque(maxlen=MAX_POINTS)
rms_y_data = deque(maxlen=MAX_POINTS)
rms_z_data = deque(maxlen=MAX_POINTS)
rms_total_data = deque(maxlen=MAX_POINTS)

print("Connecting to Arduino Nano...")

arduino = serial.Serial(PORT, BAUD_RATE, timeout=2)
time.sleep(2)

print("Connected! Starting live vibration graph...")

plt.ion()

fig, ax = plt.subplots(figsize=(11, 6))

line_x, = ax.plot([], [], label="X-axis RMS")
line_y, = ax.plot([], [], label="Y-axis RMS")
line_z, = ax.plot([], [], label="Z-axis RMS")
line_total, = ax.plot([], [], label="Total RMS", linewidth=2)

ax.set_title("Smart Vibration Measurement System")
ax.set_xlabel("Time (seconds)")
ax.set_ylabel("Vibration RMS (g)")
ax.legend()
ax.grid(True)

start_time = time.time()

try:
    while True:
        raw_data = arduino.readline().decode(
            "utf-8", errors="ignore"
        ).strip()

        values = raw_data.split(",")

        if len(values) != 5:
            continue

        try:
            sensor_time = int(values[0])
            rms_x = float(values[1])
            rms_y = float(values[2])
            rms_z = float(values[3])
            rms_total = float(values[4])

        except ValueError:
            continue

        elapsed = (sensor_time - 4194) / 1000.0

        timestamps.append(elapsed)
        rms_x_data.append(rms_x)
        rms_y_data.append(rms_y)
        rms_z_data.append(rms_z)
        rms_total_data.append(rms_total)

        line_x.set_data(timestamps, rms_x_data)
        line_y.set_data(timestamps, rms_y_data)
        line_z.set_data(timestamps, rms_z_data)
        line_total.set_data(timestamps, rms_total_data)

        ax.relim()
        ax.autoscale_view()

        plt.pause(0.01)

except KeyboardInterrupt:
    print("Stopping live graph...")

finally:
    arduino.close()
    plt.close("all")
    print("Serial connection closed.")
