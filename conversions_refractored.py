class ConversionNotPossible(Exception):
    pass

def convert(fromUnit: str, toUnit: str, value: float) -> float:
    fromUnit = fromUnit.lower()
    toUnit = toUnit.lower()

    temperature_units = {"c", "f", "k"}
    distance_units = {"m", "yd", "mi"}

    if fromUnit == toUnit:
        return value

    if fromUnit in temperature_units and toUnit in temperature_units:
        if fromUnit == "c":
            if toUnit == "k":
                return round(value + 273.15,2)
            elif toUnit == "f":
                return round((value * 9.0/5.0) + 32.0,2)
        elif fromUnit == "f":
            if toUnit == "c":
                return round((value - 32.0) * 5.0/9.0,2)
            elif toUnit == "k":
                return round((value - 32.0) * 5.0/9.0 + 273.15,2)
        elif fromUnit == "k":
            if toUnit == "c":
                return round(value - 273.15,2)
            elif toUnit == "f":
                return round((value - 273.15) * 9.0/5.0 + 32.0,2)
            
    distance_conversion = {
        "m": 1.0,
        "yd": 0.9144,
        "mi": 1609.34,
    }

    if fromUnit in distance_units and toUnit in distance_units:
        value_in_meters = value * distance_conversion[fromUnit]
        return round(value_in_meters / distance_conversion[toUnit],2)

    raise ConversionNotPossible(f"Cannot convert from {fromUnit} to {toUnit}")