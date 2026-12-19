"""RC circuit time constant and charging curve.

The time constant tau = R x C. A capacitor charges to about 63% of the
supply voltage in one time constant and is ~99% charged after 5 tau.
"""

import math


def time_constant(resistance_ohms: float, capacitance_farads: float) -> float:
    """Return tau = R * C in seconds."""
    return resistance_ohms * capacitance_farads


def charging_voltage(v_supply: float, t: float, tau: float) -> float:
    """Capacitor voltage at time t while charging from 0 V."""
    return v_supply * (1 - math.exp(-t / tau))


def main() -> None:
    print("RC Circuit Calculator")
    r = float(input("Resistance (ohms): "))
    c_uf = float(input("Capacitance (microfarads): "))
    v_supply = float(input("Supply voltage (V): "))

    tau = time_constant(r, c_uf * 1e-6)
    print(f"\nTime constant tau = {tau * 1000:.3f} ms")
    print(f"Fully charged (~5 tau) after {5 * tau * 1000:.3f} ms\n")
    print(" t (tau) | Capacitor voltage")
    print("---------+------------------")
    for multiple in range(0, 6):
        v = charging_voltage(v_supply, multiple * tau, tau)
        print(f"   {multiple}     | {v:.3f} V ({v / v_supply * 100:.1f}%)")


if __name__ == "__main__":
    main()
