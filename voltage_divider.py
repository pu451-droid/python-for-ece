"""Voltage divider calculator.

Vout = Vin * R2 / (R1 + R2)

Useful for scaling a sensor output down to an ADC's input range,
setting a reference voltage, and similar everyday ECE tasks.
"""


def voltage_divider(vin: float, r1: float, r2: float) -> float:
    """Return the output voltage of a divider (R1 top, R2 to ground)."""
    if r1 < 0 or r2 < 0:
        raise ValueError("Resistances cannot be negative.")
    if r1 + r2 == 0:
        raise ValueError("R1 + R2 cannot be zero.")
    return vin * r2 / (r1 + r2)


def main() -> None:
    print("Voltage Divider Calculator")
    vin = float(input("Input voltage Vin (V): "))
    r1 = float(input("R1 - top resistor (ohms): "))
    r2 = float(input("R2 - bottom resistor (ohms): "))

    vout = voltage_divider(vin, r1, r2)
    current_ma = vin / (r1 + r2) * 1000
    print(f"\nVout = {vout:.3f} V")
    print(f"Current through divider = {current_ma:.3f} mA")


if __name__ == "__main__":
    main()
