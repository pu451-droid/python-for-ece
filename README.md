# Python for ECE 🐍

Small Python scripts connecting my first-semester programming basics with
electronics concepts. No heavy dependencies — everything runs on plain
Python 3, with matplotlib used only optionally for plotting.

## Scripts

| File | What it does |
|---|---|
| `voltage_divider.py` | Voltage divider output + divider current |
| `rc_circuit.py` | RC time constant and capacitor charging curve (0–5τ) |
| `sine_wave.py` | Generates sine wave samples, saves them to CSV, plots if matplotlib is available |
| `moving_average_filter.py` | Smooths a noisy sensor signal with a moving average filter |
| `ohms_law_power.py` | Ohm's law + power dissipation |
| `capacitor_networks.py` | Capacitors in series and parallel |
| `fourier_square_wave.py` | Square wave built from sine harmonics (Fourier series) |
| `sampling_aliasing.py` | Nyquist sampling and aliasing demo |
| `temperature_sensor.py` | LM35 temperature sensor + ADC conversion table |
| `led_resistor.py` | LED series resistor with nearest E12 standard value |
| `binary_counter.py` | 4-bit binary counter simulation |

## Run

```bash
python3 voltage_divider.py
python3 rc_circuit.py
python3 sine_wave.py
python3 moving_average_filter.py
python3 ohms_law_power.py
python3 capacitor_networks.py
python3 fourier_square_wave.py
python3 sampling_aliasing.py
python3 temperature_sensor.py
python3 led_resistor.py
python3 binary_counter.py
```

## Example

```text
$ python3 moving_average_filter.py
Sample | Noisy reading | Filtered (window = 5)
-------+---------------+----------------------
   1   |    3.384 V    |    3.384 V
   2   |    3.015 V    |    3.199 V
  ...
Average error before filtering: 0.159 V
Average error after filtering:  0.084 V
```

## Author

**Puneet Singh** — ECE undergraduate, Shiv Nadar University.
