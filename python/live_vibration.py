
import serial
import time
import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import deque

PORT = "COM4"
BAUD_RATE = 115200

MAX_POINTS = 100
RMS_WINDOW = 100
UPDATE_EVERY = 5

window_x = deque(maxlen=RMS_WINDOW)
window_y = deque(maxlen=RMS_WINDOW)
window_z = deque(maxlen=RMS_WINDOW)

timestamps = deque(maxlen=MAX_POINTS)
rms_x_data = deque(maxlen=MAX_POINTS)
rms_y_data = deque(maxlen=MAX_POINTS)
rms_z_data = deque(maxlen=MAX_POINTS)
rms_total_data = deque(maxlen=MAX_POINTS)

first_timestamp = None
sample_count = 0
last_update = 0


def calculate_rms(data):
    mean_value = sum(data) / len(data)
    return math.sqrt(
        sum((value - mean_value) ** 2 for value in data) / len(data)
    )


print("Connecting to Arduino Nano...")

arduino = serial.Serial(
    PORT,
    BAUD_RATE,
    timeout=0
)

time.sleep(2)
arduino.reset_input_buffer()

print("Connected! Starting live vibration graph...")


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


def update_graph(frame):
    global first_timestamp, sample_count, last_update

    # Read all currently available serial data without blocking
    while arduino.in_waiting:
        raw_data = arduino.readline().decode(
            "utf-8", errors="ignore"
        ).strip()

        values = raw_data.split(",")

        if len(values) != 4:
            continue

        try:
            sensor_time = int(values[0])
            ax_g = float(values[1])
            ay_g = float(values[2])
            az_g = float(values[3])
        except ValueError:
            continue

        if first_timestamp is None:
            first_timestamp = sensor_time

        elapsed = (sensor_time - first_timestamp) / 1_000_000.0

        window_x.append(ax_g)
        window_y.append(ay_g)
        window_z.append(az_g)

        sample_count += 1

        if len(window_x) == RMS_WINDOW:
            rms_x = calculate_rms(window_x)
            rms_y = calculate_rms(window_y)
            rms_z = calculate_rms(window_z)

            rms_total = math.sqrt(
                rms_x**2 + rms_y**2 + rms_z**2
            )

            if sample_count - last_update >= UPDATE_EVERY:
                timestamps.append(elapsed)
                rms_x_data.append(rms_x)
                rms_y_data.append(rms_y)
                rms_z_data.append(rms_z)
                rms_total_data.append(rms_total)

                last_update = sample_count

    # Update graph only when there is enough data
    if timestamps:
        line_x.set_data(timestamps, rms_x_data)
        line_y.set_data(timestamps, rms_y_data)
        line_z.set_data(timestamps, rms_z_data)
        line_total.set_data(timestamps, rms_total_data)

        ax.relim()
        ax.autoscale_view()

    return line_x, line_y, line_z, line_total


def close_serial(event):
    if arduino.is_open:
        arduino.close()
        print("Serial connection closed.")


fig.canvas.mpl_connect("close_event", close_serial)

animation = FuncAnimation(
    fig,
    update_graph,
    interval=50,
    blit=False,
    cache_frame_data=False
)

plt.show()

if arduino.is_open:
    arduino.close()

print("Live vibration graph stopped.")
