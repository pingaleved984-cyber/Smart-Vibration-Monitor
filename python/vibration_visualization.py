
import numpy as np
import matplotlib.pyplot as plt

# SMART VIBRATION MONITORING SYSTEM
# Signal visualization and FFT analysis
# SIMULATED DATA ONLY

# Sampling configuration
sampling_rate = 100
duration = 5
N = sampling_rate * duration

time_values = np.arange(N) / sampling_rate

# Simulated acceleration signals in g
ax = 0.20 * np.sin(2 * np.pi * 10 * time_values)
ay = 0.15 * np.sin(2 * np.pi * 15 * time_values)
az = 1.0 + 0.10 * np.sin(2 * np.pi * 20 * time_values)

# Remove mean and gravity offset
ax_vibration = ax - np.mean(ax)
ay_vibration = ay - np.mean(ay)
az_vibration = az - np.mean(az)

# Calculate FFT for each axis
fft_x = np.fft.rfft(ax_vibration)
fft_y = np.fft.rfft(ay_vibration)
fft_z = np.fft.rfft(az_vibration)

frequencies = np.fft.rfftfreq(N, d=1/sampling_rate)

# Single-sided amplitude spectrum
amplitude_x = 2 * np.abs(fft_x) / N
amplitude_y = 2 * np.abs(fft_y) / N
amplitude_z = 2 * np.abs(fft_z) / N

# Correct DC and Nyquist scaling
amplitude_x[0] /= 2
amplitude_y[0] /= 2
amplitude_z[0] /= 2

if N % 2 == 0:
    amplitude_x[-1] /= 2
    amplitude_y[-1] /= 2
    amplitude_z[-1] /= 2

# Display dominant frequencies
print("SMART VIBRATION MONITORING SYSTEM")
print("SIMULATED FFT ANALYSIS")
print("-" * 40)

for name, spectrum in [
    ("X-axis", amplitude_x),
    ("Y-axis", amplitude_y),
    ("Z-axis", amplitude_z)
]:
    peak_index = np.argmax(spectrum[1:]) + 1
    print(
        f"{name} dominant frequency: "
        f"{frequencies[peak_index]:.2f} Hz"
    )

# Plot time-domain signals
plt.figure(figsize=(11, 6))

plt.plot(time_values, ax_vibration, label="X-axis")
plt.plot(time_values, ay_vibration, label="Y-axis")
plt.plot(time_values, az_vibration, label="Z-axis")

plt.title("Vibration Signal - Time Domain")
plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (g)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Plot frequency-domain signals
plt.figure(figsize=(11, 6))

plt.plot(frequencies, amplitude_x, label="X-axis")
plt.plot(frequencies, amplitude_y, label="Y-axis")
plt.plot(frequencies, amplitude_z, label="Z-axis")

plt.title("Vibration Frequency Spectrum - FFT")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude (g)")
plt.xlim(0, 40)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
