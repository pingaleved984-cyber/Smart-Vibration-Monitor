
import numpy as np
import time
import random

# SMART VIBRATION MONITORING SYSTEM
# RMS vibration analysis using simulated data

print("=" * 55)
print(" SMART VIBRATION MONITORING SYSTEM")
print(" RMS VIBRATION ANALYSIS")
print("=" * 55)

# Sampling configuration
sampling_rate = 100
duration = 2
total_samples = sampling_rate * duration

# Generate simulated acceleration data in g
time_values = np.arange(total_samples) / sampling_rate

ax = 0.20 * np.sin(2 * np.pi * 10 * time_values)
ay = 0.15 * np.sin(2 * np.pi * 15 * time_values)
az = 1.0 + 0.10 * np.sin(2 * np.pi * 20 * time_values)

# Remove mean acceleration (including gravity offset)
ax_vibration = ax - np.mean(ax)
ay_vibration = ay - np.mean(ay)
az_vibration = az - np.mean(az)

# Calculate RMS for each axis
rms_x = np.sqrt(np.mean(ax_vibration ** 2))
rms_y = np.sqrt(np.mean(ay_vibration ** 2))
rms_z = np.sqrt(np.mean(az_vibration ** 2))

# Calculate overall vector RMS
overall_rms = np.sqrt(
    rms_x**2 + rms_y**2 + rms_z**2
)

# Convert g to m/s²
conversion = 9.80665

print("\nSIMULATED MEASUREMENT RESULTS")
print("-" * 55)

print(f"X-axis RMS: {rms_x:.4f} g")
print(f"Y-axis RMS: {rms_y:.4f} g")
print(f"Z-axis RMS: {rms_z:.4f} g")

print("-" * 55)

print(f"Overall RMS: {overall_rms:.4f} g")
print(f"Overall RMS: {overall_rms * conversion:.4f} m/s²")

print("-" * 55)
print("Analysis completed.")
