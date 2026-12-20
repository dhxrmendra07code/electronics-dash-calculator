import unittest
from calculator import voltage, current, power


class CalculatorTests(unittest.TestCase):
    def test_voltage(self):
        self.assertAlmostEqual(voltage(0.02, 1000), 20)

    def test_current(self):
        self.assertAlmostEqual(current(5, 1000), 0.005)

    def test_power(self):
        self.assertAlmostEqual(power(5, 0.02), 0.1)

    def test_zero_resistance(self):
        with self.assertRaises(ValueError):
            current(5, 0)


if __name__ == '__main__':
    unittest.main()
