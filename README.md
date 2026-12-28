# Command-Line Unit Converter

## Project Description

The Command-Line Unit Converter is a simple Python application that converts length, weight and temperature using functions, conditional statements, loops and exception handling.

The program provides a user-friendly menu and handles invalid inputs without crashing.

## Objective

To practise Python functions, user input, conditions, loops and exception handling through a real-world application.

## Features

- Kilometers to Miles conversion
- Kilograms to Pounds conversion
- Celsius to Fahrenheit conversion
- Menu-driven interface
- Invalid input handling
- Empty input handling
- Two decimal place precision
- Continuous execution until Exit
- Negative distance and weight validation

## Technologies Used

- Python 3
- VS Code
- GitHub

## Conversion Formulas

| Conversion | Formula |
|---|---|
| Kilometers to Miles | km × 0.621371 |
| Kilograms to Pounds | kg × 2.20462 |
| Celsius to Fahrenheit | (°C × 9/5) + 32 |

## Project Structure

```text
Command-Line-Unit-Converter/
├── converter.py
└── README.md
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Execute the following command:

```bash
python converter.py
```

## Sample Output

```text
=== Unit Converter ===
1) Kilometers to Miles
2) Kilograms to Pounds
3) Celsius to Fahrenheit
0) Exit

Choose: 3
Temperature in °C: 37
37.00 °C = 98.60 °F

Choose: 2
Weight in kg: abc
That is not a number. Try again.
Weight in kg: 5
5.00 kg = 11.02 pounds

Choose: 1
Distance in km: 10
10.00 km = 6.21 miles

Choose: 0
Thank you for using Unit Converter!
```

## Concepts Used

- Functions
- While loops
- If-elif-else statements
- User input
- Exception handling
- Type conversion
- Formatted strings

## Testing

| Test | Input | Expected Result |
|---|---|---|
| Length | 10 km | 6.21 miles |
| Weight | 5 kg | 11.02 pounds |
| Temperature | 37°C | 98.60°F |
| Invalid input | abc | Error message |
| Empty input | Blank | Error message |
| Invalid option | 9 | Retry message |
| Exit | 0 | Program terminates |

## Advantages

- Easy to understand and use.
- Beginner-friendly Python project.
- Prevents crashes caused by common invalid inputs.
- No external libraries required.
- Easy to extend with additional conversions.

## Future Enhancements

- Add meters to feet conversion.
- Add Fahrenheit to Celsius conversion.
- Add grams to kilograms conversion.
- Develop a graphical user interface.
- Store conversion history.

## Conclusion

This project demonstrates the practical implementation of Python fundamentals by developing a menu-driven unit converter with input validation and error handling.

## Author

**Badugu Aashritha**

Python Mini Project – Command-Line Unit Converter
