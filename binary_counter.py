"""Binary counter simulation.

A 4-bit binary counter counts 0-15 in binary, like the LEDs on a
digital electronics lab board. Each bit toggles at half the speed
of the bit before it (frequency division).
"""


def main():
    bits = 4
    print("4-Bit Binary Counter")
    print("Count | Binary | LEDs (MSB -> LSB)")
    print("------+--------+------------------")
    for count in range(2 ** bits):
        binary = format(count, f"0{bits}b")
        leds = " ".join("ON " if b == "1" else "off" for b in binary)
        print(f"  {count:2d}  |  {binary}  | {leds}")
    print("\nAfter 15 it wraps back to 0 (overflow).")


if __name__ == "__main__":
    main()
