# Electronics Calculator

A small Python command-line utility for calculating voltage, current, and electrical power using Ohm's law and the DC power equation. This is a starter project for learning Python and basic electronics.

## Usage

Requires Python 3; no third-party packages are needed.

```bash
python calculator.py voltage 0.02 1000  # 20 V (amps, ohms)
python calculator.py current 5 1000    # 0.005 A (volts, ohms)
python calculator.py power 5 0.02      # 0.1 W (volts, amps)
python -m unittest discover -v
```

All inputs use SI units. These formulas assume simple DC circuit conditions; this is an educational tool, not a circuit simulator or safety calculator.

## Tests

The included tests cover the three formulas and division by zero.
