import unittest
import conversions
import conversions_refractored as cr

#Conversion tests
class TestConversions(unittest.TestCase):

    def run_cases(self, func, cases, label_from, label_to):
        for value, expected in cases:
            result = func(value)
            print(f"Testing {value} {label_from} -> {result} {label_to} (expected {expected} {label_to})")
            self.assertAlmostEqual(result, expected, places=2)

    def test_convertCelsiusToFahrenheit(self):
        cases = [(0, 32), (100, 212), (-40, -40), (25, 77), (300, 572)]
        self.run_cases(conversions.convertCelsiusToFahrenheit, cases, "°C", "°F")

    def test_convertCelsiusToKelvin(self):
        cases = [(0, 273.15), (100, 373.15), (-273.15, 0), (25, 298.15), (300, 573.15)]
        self.run_cases(conversions.convertCelsiusToKelvin, cases, "°C", "K")

    def test_convertFahrenheitToCelsius(self):
        cases = [(32, 0), (212, 100), (-40, -40), (77, 25), (572, 300)]
        self.run_cases(conversions.convertFahrenheitToCelsius, cases, "°F", "°C")

    def test_convertFahrenheitToKelvin(self):
        cases = [(32, 273.15), (212, 373.15), (-40, 233.15), (77, 298.15), (572, 573.15)]
        self.run_cases(conversions.convertFahrenheitToKelvin, cases, "°F", "K")

    def test_convertKelvinToCelsius(self):
        cases = [(273.15, 0), (373.15, 100), (0, -273.15), (298.15, 25), (573.15, 300)]
        self.run_cases(conversions.convertKelvinToCelsius, cases, "K", "°C")

    def test_convertKelvinToFahrenheit(self):
        cases = [(273.15, 32), (373.15, 212), (0, -459.67), (298.15, 77), (573.15, 572)]
        self.run_cases(conversions.convertKelvinToFahrenheit, cases, "K", "°F")

#Conversion Refractor tests
class TestConversionsRefactored(unittest.TestCase):

    def run_cases(self, fromUnit, toUnit, cases):
        for value, expected in cases:
            result = cr.convert(fromUnit, toUnit, value)
            print(f"Testing {value} {fromUnit.upper()} -> {result} {toUnit.upper()} (expected {expected} {toUnit.upper()})")
            self.assertAlmostEqual(result, expected, places=2)

    def test_temperature_conversions(self):
        self.run_cases("c", "f", [(0, 32), (100, 212), (-40, -40), (25, 77), (300, 572)])
        self.run_cases("c", "k", [(0, 273.15), (100, 373.15), (-273.15, 0), (25, 298.15), (300, 573.15)])
        self.run_cases("f", "c", [(32, 0), (212, 100), (-40, -40), (77, 25), (572, 300)])
        self.run_cases("f", "k", [(32, 273.15), (212, 373.15), (-40, 233.15), (77, 298.15), (572, 573.15)])
        self.run_cases("k", "c", [(273.15, 0), (373.15, 100), (0, -273.15), (298.15, 25), (573.15, 300)])
        self.run_cases("k", "f", [(273.15, 32), (373.15, 212), (0, -459.67), (298.15, 77), (573.15, 572)])

    def test_distance_conversions(self):
        self.run_cases("m", "yd", [(1, 1.09361), (10, 10.9361), (100, 109.361), (0, 0), (1609.34, 1760)])
        self.run_cases("yd", "m", [(1, 0.9144), (10, 9.144), (100, 91.44), (0, 0), (1760, 1609.34)])
        self.run_cases("mi", "m", [(1, 1609.34), (0.5, 804.67), (10, 16093.4), (0, 0), (2, 3218.68)])
        self.run_cases("m", "mi", [(1609.34, 1), (804.67, 0.5), (3218.68, 2), (0, 0), (10000, 6.21371)])
        self.run_cases("yd", "mi", [(1760, 1), (880, 0.5), (3520, 2), (0, 0), (100, 0.05682)])

    def test_same_unit(self):
        cases = [("c", 100), ("f", 32), ("k", 273.15), ("m", 50), ("mi", 1)]
        for unit, value in cases:
            result = cr.convert(unit, unit, value)
            print(f"Testing {value} {unit.upper()} -> {result} {unit.upper()} (expected {value} {unit.upper()})")
            self.assertAlmostEqual(result, value, places=2)

    def test_invalid_conversion(self):
        with self.assertRaises(cr.ConversionNotPossible):
            cr.convert("c", "m", 100)
        with self.assertRaises(cr.ConversionNotPossible):
            cr.convert("yd", "k", 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)