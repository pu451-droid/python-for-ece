"""Sine wave sample generator.

Generates samples of v(t) = A * sin(2*pi*f*t), prints the first few,
saves all samples to sine_wave.csv, and plots them if matplotlib
is installed (optional - the script works without it).
"""

import csv
import math


def generate_sine(amplitude: float, frequency_hz: float,
                  sample_rate_hz: float, duration_s: float):
    """Yield (time, voltage) samples of a sine wave."""
    sample_count = int(sample_rate_hz * duration_s)
    for n in range(sample_count):
        t = n / sample_rate_hz
        v = amplitude * math.sin(2 * math.pi * frequency_hz * t)
        yield t, v


def main() -> None:
    amplitude = 5.0        # volts (peak)
    frequency = 50.0       # Hz, like mains frequency in India
    sample_rate = 1000.0   # samples per second
    duration = 0.1         # seconds (5 full cycles at 50 Hz)

    samples = list(generate_sine(amplitude, frequency, sample_rate, duration))

    print(f"Generated {len(samples)} samples of a {frequency:.0f} Hz sine wave")
    print("First 5 samples:")
    for t, v in samples[:5]:
        print(f"  t = {t * 1000:6.2f} ms   v = {v:+.3f} V")

    with open("sine_wave.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time_s", "voltage_v"])
        writer.writerows(samples)
    print("Saved all samples to sine_wave.csv")

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping plot "
              "(pip install matplotlib to enable it).")
        return

    times = [t * 1000 for t, _ in samples]
    voltages = [v for _, v in samples]
    plt.plot(times, voltages)
    plt.xlabel("Time (ms)")
    plt.ylabel("Voltage (V)")
    plt.title(f"{frequency:.0f} Hz sine wave, {amplitude:.0f} V peak")
    plt.grid(True)
    plt.savefig("sine_wave.png")
    print("Saved plot to sine_wave.png")


if __name__ == "__main__":
    main()
