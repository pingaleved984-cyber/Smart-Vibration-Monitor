
import serial
import numpy as np
import matplotlib.pyplot as plt
import time

PORT = "COM4"
BAUD_RATE = 115200
SAMPLES = 1024

print("Connecting to Arduino...")

ser = serial.Serial(PORT, BAUD_RATE, timeout=2)
time.sleep(2)
ser.reset_input_buffer()

timestamps = []
x_data = []
y_data = []
z_data = []

print(f"Collecting {SAMPLES} vibration samples...")
print("Keep the sensor steady during collection.")

while len(timestamps) < SAMPLES:
    try:
        line = ser.readline().decode("utf-8", errors="ignore").strip()
        values = line.split(",")

        if len(values) != 4:
            continue

        timestamp = int(values[0])
        ax = float(values[1])
        ay = float(values[2])
        az = float(values[3])

        timestamps.append(timestamp)
        x_data.append(ax)
        y_data.append(ay)
        z_data.append(az)

        if len(timestamps) % 100 == 0:
            print(f"Collected: {len(timestamps)}/{SAMPLES}")

    except (ValueError, IndexError):
        continue

ser.close()

print("Data collection complete.")

# Convert data to NumPy arrays
timestamps = np.array(timestamps)
x_data = np.array(x_data)
y_data = np.array(y_data)
z_data = np.array(z_data)

# Estimate actual sampling frequency from timestamps
time_differences = np.diff(timestamps) / 1_000_000
sampling_frequency = 1 / np.median(time_differences)

print(f"Estimated sampling frequency: {sampling_frequency:.2f} Hz")

# Remove gravity/DC component
x_data = x_data - np.mean(x_data)
y_data = y_data - np.mean(y_data)
z_data = z_data - np.mean(z_data)

# Apply Hann window
window = np.hanning(SAMPLES)

# Calculate FFT
fft_x = np.fft.rfft(x_data * window)
fft_y = np.fft.rfft(y_data * window)
fft_z = np.fft.rfft(z_data * window)

frequencies = np.fft.rfftfreq(SAMPLES, d=1/sampling_frequency)

# Calculate amplitude spectrum
amplitude_x = 2 * np.abs(fft_x) / np.sum(window)
amplitude_y = 2 * np.abs(fft_y) / np.sum(window)
amplitude_z = 2 * np.abs(fft_z) / np.sum(window)

# Ignore zero frequency when finding peaks
peak_x = np.argmax(amplitude_x[1:]) + 1
peak_y = np.argmax(amplitude_y[1:]) + 1
peak_z = np.argmax(amplitude_z[1:]) + 1

print("\nDominant frequency results:")
print(f"X-axis: {frequencies[peak_x]:.2f} Hz")
print(f"Y-axis: {frequencies[peak_y]:.2f} Hz")
print(f"Z-axis: {frequencies[peak_z]:.2f} Hz")

# Plot FFT spectrum
plt.figure(figsize=(11, 6))

plt.plot(frequencies, amplitude_x, label="X-axis")
plt.plot(frequencies, amplitude_y, label="Y-axis")
plt.plot(frequencies, amplitude_z, label="Z-axis")

plt.title("Vibration Frequency Analysis using FFT")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Acceleration Amplitude (g)")
plt.xlim(0, sampling_frequency / 2)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
