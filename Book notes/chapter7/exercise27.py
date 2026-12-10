# Converts a list of Fahrenheit reading to Celsius and
# returns their mean average.

"""
Big O Analysis:
- Time Complexity: O(N) where N is the number of Fahrenheit readings
- The first loop runs N times to convert each reading to celcius(N steps)
- The second loop runs N times to sum the Celsius values (N steps)
- Because the loops run on after another sequencially rather that nested
- inside each other we add them: N + N = 2N steps
- Dropping constants : O(2N) to O(N)
"""


def average_celcius(fahrenheit_readings):
    celsius_numbers = []

    for fahrenheit_reading in fahrenheit_readings:
        celsius_conversion = (fahrenheit_reading - 32) / 1.8
        celsius_numbers.append(celsius_conversion)

    total_celsius = 0.0
    for celsius_number in celsius_numbers:
        total_celsius += celsius_number

    return total_celsius / len(celsius_numbers)


readings_f = [50.0, 59.0, 68.0, 77.0]
print(average_celcius(readings_f))
