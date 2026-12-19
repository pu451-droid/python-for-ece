"""Fourier series: building a square wave from sine waves.

A square wave = sin(x) + sin(3x)/3 + sin(5x)/5 + sin(7x)/7 + ...
Only odd harmonics, each weaker than the last. Adding more terms
makes the corners sharper (with a little overshoot - Gibbs phenomenon).

Uses numpy/matplotlib if available, otherwise plain Python and
prints a few sample values.
"""
import math

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False


def square_wave_approx(x, terms):
    total = 0.0
    for k in range(terms):
        n = 2 * k + 1          # odd harmonics: 1, 3, 5, 7, ...
        total += math.sin(n * x) / n
    return (4 / math.pi) * total


def main():
    print("Fourier Square Wave Approximation")
    for terms in (1, 3, 5, 10, 50):
        # At x = pi/2 the ideal square wave equals +1
        value = square_wave_approx(math.pi / 2, terms)
        print(f"  {terms:2d} term(s): value at pi/2 = {value:.4f} (ideal = 1.0000)")

    if HAS_NUMPY:
        x = np.linspace(0, 2 * np.pi, 1000)
        for terms in (1, 5, 25):
            y = sum(np.sin((2 * k + 1) * x) / (2 * k + 1)
                    for k in range(terms)) * (4 / np.pi)
            print(f"  numpy check, {terms} terms: max = {y.max():.4f}")
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            for terms in (1, 3, 10):
                y = sum(np.sin((2 * k + 1) * x) / (2 * k + 1)
                        for k in range(terms)) * (4 / np.pi)
                plt.plot(x, y, label=f"{terms} term(s)")
            plt.legend()
            plt.title("Square wave from sine harmonics")
            plt.savefig("fourier_square_wave.png", dpi=120)
            print("Saved plot to fourier_square_wave.png")
        except ImportError:
            print("(matplotlib not available, skipped plot)")
    else:
        print("(numpy not available, used plain Python)")


if __name__ == "__main__":
    main()
