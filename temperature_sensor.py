"""Temperature sensor conversion (LM35 style).

An LM35 outputs 10 mV per degree Celsius, so:
  temperature (C) = voltage (V) * 100
Combined with an Arduino 10-bit ADC (0-1023 for 0-5 V):
  voltage = adc * 5 / 1023
"""


def adc_to_celsius(adc, vref=5.0, bits=10):
    voltage = adc * vref / (2 ** bits - 1)
    return voltage * 100


def main():
    print("LM35 Temperature Sensor")
    print("ADC | Voltage | Temp (C) | Temp (F)")
    print("----+---------+----------+---------")
    for adc in (0, 51, 61, 82, 102, 153, 205):
        celsius = adc_to_celsius(adc)
        fahrenheit = celsius * 9 / 5 + 32
        voltage = adc * 5 / 1023
        print(f"{adc:3d} | {voltage:.3f} V |  {celsius:6.1f}  |  {fahrenheit:6.1f}")


if __name__ == "__main__":
    main()
