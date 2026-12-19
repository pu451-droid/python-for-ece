"""LED series resistor calculator.

An LED needs a resistor in series to limit current:
  R = (supply voltage - LED forward voltage) / desired current
Also suggests the nearest standard E12 resistor value.
"""

E12 = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82]


def nearest_e12(value):
    """Nearest standard E12 resistor value (always round up to be safe)."""
    decade = 1
    while value > 82 * decade:
        decade *= 10
    for base in E12:
        if base * decade >= value:
            return base * decade
    return 100 * decade


def main():
    print("LED Resistor Calculator")
    supply = float(input("Supply voltage (V): "))
    led_v = float(input("LED forward voltage (V, red ~2.0, white/blue ~3.2): "))
    current_ma = float(input("Desired LED current (mA, typical 10-20): "))

    if supply <= led_v or current_ma <= 0:
        print("Supply must be higher than LED voltage, current must be positive.")
        return

    resistance = (supply - led_v) / (current_ma / 1000)
    standard = nearest_e12(resistance)
    actual_ma = (supply - led_v) / standard * 1000
    power_w = (supply - led_v) * (actual_ma / 1000)

    print(f"\nCalculated resistance = {resistance:.1f} ohms")
    print(f"Nearest E12 value     = {standard} ohms")
    print(f"Actual LED current    = {actual_ma:.1f} mA")
    print(f"Resistor power        = {power_w:.3f} W (a 0.25 W resistor is fine)"
          if power_w < 0.25 else
          f"Resistor power        = {power_w:.3f} W (use a higher-rated resistor)")


if __name__ == "__main__":
    main()
