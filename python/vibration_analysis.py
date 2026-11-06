
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# SMART VIBRATION MONITORING SYSTEM
# Practice using simulated acceleration data
# ==========================================

# Simulated acceleration samples in g
# These are NOT real sensor measurements.
acceleration_g = np.array([
    0.30, -0.30, 0.60, -0.60, 0.30,
    -0.30, 0.60, -0.60, 0.30, -0.30
])

# Step 1: Calculate the average acceleration
mean_acceleration = np.mean(acceleration_g)

# Step 2: Remove the average offset
vibration_g = acceleration_g - mean_acceleration

# Step 3: Calculate RMS vibration
rms_g = np.sqrt(np.mean(vibration_g ** 2))

# Step 4: Convert acceleration from g to m/s^2
rms_ms2 = rms_g * 9.80665

# Step 5: Display the results
print("=" * 40)
print(" SMART VIBRATION MONITORING SYSTEM")
print(" SIMULATED DATA - PRACTICE ONLY")
print("=" * 40)
print(f"Mean acceleration: {mean_acceleration:.5f} g")
print(f"Vibration RMS:     {rms_g:.5f} g")
print(f"Vibration RMS:     {rms_ms2:.5f} m/s^2")
print("=" * 40)

# Step 6: Plot the vibration signal
sample_numbers = np.arange(len(vibration_g))

plt.figure(figsize=(9, 5))
plt.plot(sample_numbers, vibration_g, marker="o")
plt.axhline(y=0, linestyle="--", linewidth=1)

plt.title("Vibration Signal - Simulated Data")
plt.xlabel("Sample Number")
plt.ylabel("Acceleration Variation (g)")
plt.grid(True)
plt.tight_layout()
plt.show()
