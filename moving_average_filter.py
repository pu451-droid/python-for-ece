"""Moving average filter demo.

Sensor readings are noisy. A moving average filter smooths them by
averaging each sample with its neighbours - one of the simplest and
most useful ideas in signal processing. This demo creates a noisy
signal (a steady 3.3 V with random noise, like a sensor output) and
shows how the filter cleans it up.
"""

import random


def moving_average(samples, window_size):
    """Return the moving average of samples with the given window size."""
    if window_size <= 0:
        raise ValueError("Window size must be positive.")
    filtered = []
    for i in range(len(samples)):
        start = max(0, i - window_size + 1)
        window = samples[start:i + 1]
        filtered.append(sum(window) / len(window))
    return filtered


def main() -> None:
    random.seed(42)  # Fixed seed so the demo is reproducible
    true_value = 3.3
    noisy = [true_value + random.uniform(-0.3, 0.3) for _ in range(20)]
    filtered = moving_average(noisy, window_size=5)

    print("Sample | Noisy reading | Filtered (window = 5)")
    print("-------+---------------+----------------------")
    for i, (raw, smooth) in enumerate(zip(noisy, filtered), start=1):
        print(f"  {i:2d}   |    {raw:.3f} V    |    {smooth:.3f} V")

    raw_error = sum(abs(x - true_value) for x in noisy) / len(noisy)
    filtered_error = sum(abs(x - true_value) for x in filtered) / len(filtered)
    print(f"\nAverage error before filtering: {raw_error:.3f} V")
    print(f"Average error after filtering:  {filtered_error:.3f} V")


if __name__ == "__main__":
    main()
