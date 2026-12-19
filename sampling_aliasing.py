"""Sampling and aliasing demo.

Nyquist rule: sample at more than twice the signal frequency,
otherwise the signal "folds" and looks like a lower frequency
(aliasing). Here a 90 Hz sine sampled at 100 Hz appears as 10 Hz.
"""
import math


def apparent_frequency(signal_hz, sample_hz):
    """Frequency the sampled signal appears to have."""
    folded = signal_hz % sample_hz
    if folded > sample_hz / 2:
        folded = sample_hz - folded
    return folded


def main():
    signal = 90      # Hz
    print(f"Signal frequency: {signal} Hz")
    for sample_rate in (1000, 200, 180, 100, 95):
        apparent = apparent_frequency(signal, sample_rate)
        status = "OK" if sample_rate > 2 * signal else "ALIASING!"
        print(f"  Sample at {sample_rate:4d} Hz -> appears as "
              f"{apparent:6.1f} Hz  [{status}]")

    # Show a few aliased samples: 90 Hz sine sampled at 100 Hz
    print("\nSamples of 90 Hz sine taken at 100 Hz (looks like 10 Hz):")
    for n in range(10):
        t = n / 100
        print(f"  t = {t:.2f} s   value = {math.sin(2 * math.pi * signal * t):+.3f}")


if __name__ == "__main__":
    main()
