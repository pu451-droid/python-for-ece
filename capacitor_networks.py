"""Capacitors in series and parallel.

Capacitors behave opposite to resistors:
  parallel: Ceq = C1 + C2 + ...
  series:   1/Ceq = 1/C1 + 1/C2 + ...
Values are entered in microfarads (uF).
"""


def parallel(caps):
    return sum(caps)


def series(caps):
    return 1 / sum(1 / c for c in caps)


def main():
    print("Capacitor Networks (values in uF)")
    raw = input("Enter capacitor values separated by spaces: ")
    caps = [float(x) for x in raw.split() if float(x) > 0]
    if not caps:
        print("No valid capacitor values given.")
        return
    print(f"\nCapacitors: {caps} uF")
    print(f"Parallel equivalent = {parallel(caps):.3f} uF")
    print(f"Series equivalent   = {series(caps):.3f} uF")


if __name__ == "__main__":
    main()
