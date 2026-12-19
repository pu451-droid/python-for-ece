"""Ohm's law and electrical power.

V = I * R   and   P = V * I = I^2 * R = V^2 / R
Given voltage and resistance, prints current and power.
"""


def analyse(voltage, resistance):
    current = voltage / resistance
    power = voltage * current
    return current, power


def main():
    print("Ohm's Law + Power")
    voltage = float(input("Voltage (V): "))
    resistance = float(input("Resistance (ohms): "))
    if resistance <= 0:
        print("Resistance must be positive.")
        return
    current, power = analyse(voltage, resistance)
    print(f"\nVoltage    = {voltage:.3f} V")
    print(f"Resistance = {resistance:.3f} ohms")
    print(f"Current    = {current:.4f} A ({current * 1000:.1f} mA)")
    print(f"Power      = {power:.4f} W")


if __name__ == "__main__":
    main()
