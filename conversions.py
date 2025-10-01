def convertCelsiusToFahrenheit(tempc:float) -> float:
    return round((tempc*9/5)+32,2)

def convertCelsiusToKelvin(tempc:float) -> float:
    return round(tempc+273.15,2)

def convertFahrenheitToCelsius(tempf:float) -> float:
    return round((tempf-32)*5/9, 2)

def convertFahrenheitToKelvin(tempf:float) -> float:
    return round((tempf+459.67)*5/9,2)

def convertKelvinToCelsius(tempk:float) -> float:
    return round(tempk-273.15,2)

def convertKelvinToFahrenheit(tempk:float) -> float:
    return round(tempk*9/5-459.67,2)