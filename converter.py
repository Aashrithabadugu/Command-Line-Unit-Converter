{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "352b68c4-53ee-491b-9236-4ade2587ef7a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  3\n",
      "Temperature in °C:  37\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "37.00 °C = 98.60 °F\n",
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  0\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Thank you for using Unit Converter!\n"
     ]
    }
   ],
   "source": [
    "# Command-Line Unit Converter\n",
    "\n",
    "# Function to convert kilometers to miles\n",
    "def km_to_miles(km):\n",
    "    return km * 0.621371\n",
    "\n",
    "\n",
    "# Function to convert kilograms to pounds\n",
    "def kg_to_pounds(kg):\n",
    "    return kg * 2.20462\n",
    "\n",
    "\n",
    "# Function to convert Celsius to Fahrenheit\n",
    "def celsius_to_fahrenheit(celsius):\n",
    "    return (celsius * 9 / 5) + 32\n",
    "\n",
    "\n",
    "# Function to accept valid numerical input\n",
    "def get_number(message):\n",
    "    while True:\n",
    "        try:\n",
    "            number = float(input(message))\n",
    "\n",
    "            if not float(\"-inf\") < number < float(\"inf\"):\n",
    "                print(\"Please enter a finite number.\")\n",
    "                continue\n",
    "\n",
    "            return number\n",
    "\n",
    "        except ValueError:\n",
    "            print(\"That is not a number. Try again.\")\n",
    "\n",
    "\n",
    "# Main function\n",
    "def main():\n",
    "    while True:\n",
    "        print(\"\\n=== Unit Converter ===\")\n",
    "        print(\"1) Kilometers to Miles\")\n",
    "        print(\"2) Kilograms to Pounds\")\n",
    "        print(\"3) Celsius to Fahrenheit\")3\n",
    "        print(\"0) Exit\")\n",
    "\n",
    "        choice = input(\"Choose: \").strip()\n",
    "\n",
    "        if choice == \"1\":\n",
    "            km = get_number(\"Distance in km: \")\n",
    "\n",
    "            if km < 0:\n",
    "                print(\"Distance cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = km_to_miles(km)\n",
    "            print(f\"{km:.2f} km = {result:.2f} miles\")\n",
    "\n",
    "        elif choice == \"2\":\n",
    "            kg = get_number(\"Weight in kg: \")\n",
    "\n",
    "            if kg < 0:\n",
    "                print(\"Weight cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = kg_to_pounds(kg)\n",
    "            print(f\"{kg:.2f} kg = {result:.2f} pounds\")\n",
    "\n",
    "        elif choice == \"3\":\n",
    "            celsius = get_number(\"Temperature in °C: \")\n",
    "            result = celsius_to_fahrenheit(celsius)\n",
    "            print(f\"{celsius:.2f} °C = {result:.2f} °F\")\n",
    "\n",
    "        elif choice == \"0\":\n",
    "            print(\"Thank you for using Unit Converter!\")\n",
    "            break\n",
    "\n",
    "        else:\n",
    "            print(\"Invalid choice. Please try again.\")\n",
    "\n",
    "\n",
    "# Run the program\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "77fb83da-891b-4f76-9a45-5ded32fa5dbb",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  1\n",
      "Distance in km:  10\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "10.00 km = 6.21 miles\n",
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  0\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Thank you for using Unit Converter!\n"
     ]
    }
   ],
   "source": [
    "# Command-Line Unit Converter\n",
    "\n",
    "# Function to convert kilometers to miles\n",
    "def km_to_miles(km):\n",
    "    return km * 0.621371\n",
    "\n",
    "\n",
    "# Function to convert kilograms to pounds\n",
    "def kg_to_pounds(kg):\n",
    "    return kg * 2.20462\n",
    "\n",
    "\n",
    "# Function to convert Celsius to Fahrenheit\n",
    "def celsius_to_fahrenheit(celsius):\n",
    "    return (celsius * 9 / 5) + 32\n",
    "\n",
    "\n",
    "# Function to accept valid numerical input\n",
    "def get_number(message):\n",
    "    while True:\n",
    "        try:\n",
    "            number = float(input(message))\n",
    "\n",
    "            if not float(\"-inf\") < number < float(\"inf\"):\n",
    "                print(\"Please enter a finite number.\")\n",
    "                continue\n",
    "\n",
    "            return number\n",
    "\n",
    "        except ValueError:\n",
    "            print(\"That is not a number. Try again.\")\n",
    "\n",
    "\n",
    "# Main function\n",
    "def main():\n",
    "    while True:\n",
    "        print(\"\\n=== Unit Converter ===\")\n",
    "        print(\"1) Kilometers to Miles\")\n",
    "        print(\"2) Kilograms to Pounds\")\n",
    "        print(\"3) Celsius to Fahrenheit\")\n",
    "        print(\"0) Exit\")\n",
    "\n",
    "        choice = input(\"Choose: \").strip()\n",
    "\n",
    "        if choice == \"1\":\n",
    "            km = get_number(\"Distance in km: \")\n",
    "\n",
    "            if km < 0:\n",
    "                print(\"Distance cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = km_to_miles(km)\n",
    "            print(f\"{km:.2f} km = {result:.2f} miles\")\n",
    "\n",
    "        elif choice == \"2\":\n",
    "            kg = get_number(\"Weight in kg: \")\n",
    "\n",
    "            if kg < 0:\n",
    "                print(\"Weight cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = kg_to_pounds(kg)\n",
    "            print(f\"{kg:.2f} kg = {result:.2f} pounds\")\n",
    "\n",
    "        elif choice == \"3\":\n",
    "            celsius = get_number(\"Temperature in °C: \")\n",
    "            result = celsius_to_fahrenheit(celsius)\n",
    "            print(f\"{celsius:.2f} °C = {result:.2f} °F\")\n",
    "\n",
    "        elif choice == \"0\":\n",
    "            print(\"Thank you for using Unit Converter!\")\n",
    "            break\n",
    "\n",
    "        else:\n",
    "            print(\"Invalid choice. Please try again.\")\n",
    "\n",
    "\n",
    "# Run the program\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "c1288fec-a61a-48ce-8d14-db1baf44e762",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  2\n",
      "Weight in kg:  5\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "5.00 kg = 11.02 pounds\n",
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  0\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Thank you for using Unit Converter!\n"
     ]
    }
   ],
   "source": [
    "# Command-Line Unit Converter\n",
    "\n",
    "# Function to convert kilometers to miles\n",
    "def km_to_miles(km):\n",
    "    return km * 0.621371\n",
    "\n",
    "\n",
    "# Function to convert kilograms to pounds\n",
    "def kg_to_pounds(kg):\n",
    "    return kg * 2.20462\n",
    "\n",
    "\n",
    "# Function to convert Celsius to Fahrenheit\n",
    "def celsius_to_fahrenheit(celsius):\n",
    "    return (celsius * 9 / 5) + 32\n",
    "\n",
    "\n",
    "# Function to accept valid numerical input\n",
    "def get_number(message):\n",
    "    while True:\n",
    "        try:\n",
    "            number = float(input(message))\n",
    "\n",
    "            if not float(\"-inf\") < number < float(\"inf\"):\n",
    "                print(\"Please enter a finite number.\")\n",
    "                continue\n",
    "\n",
    "            return number\n",
    "\n",
    "        except ValueError:\n",
    "            print(\"That is not a number. Try again.\")\n",
    "\n",
    "\n",
    "# Main function\n",
    "def main():\n",
    "    while True:\n",
    "        print(\"\\n=== Unit Converter ===\")\n",
    "        print(\"1) Kilometers to Miles\")\n",
    "        print(\"2) Kilograms to Pounds\")\n",
    "        print(\"3) Celsius to Fahrenheit\")\n",
    "        print(\"0) Exit\")\n",
    "\n",
    "        choice = input(\"Choose: \").strip()\n",
    "\n",
    "        if choice == \"1\":\n",
    "            km = get_number(\"Distance in km: \")\n",
    "\n",
    "            if km < 0:\n",
    "                print(\"Distance cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = km_to_miles(km)\n",
    "            print(f\"{km:.2f} km = {result:.2f} miles\")\n",
    "\n",
    "        elif choice == \"2\":\n",
    "            kg = get_number(\"Weight in kg: \")\n",
    "\n",
    "            if kg < 0:\n",
    "                print(\"Weight cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = kg_to_pounds(kg)\n",
    "            print(f\"{kg:.2f} kg = {result:.2f} pounds\")\n",
    "\n",
    "        elif choice == \"3\":\n",
    "            celsius = get_number(\"Temperature in °C: \")\n",
    "            result = celsius_to_fahrenheit(celsius)\n",
    "            print(f\"{celsius:.2f} °C = {result:.2f} °F\")\n",
    "\n",
    "        elif choice == \"0\":\n",
    "            print(\"Thank you for using Unit Converter!\")\n",
    "            break\n",
    "\n",
    "        else:\n",
    "            print(\"Invalid choice. Please try again.\")\n",
    "\n",
    "\n",
    "# Run the program\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "f792dfef-6109-4445-a2ef-c6378d696a4f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  2\n",
      "Weight in kg:  abc\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "That is not a number. Try again.\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Weight in kg:  1\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1.00 kg = 2.20 pounds\n",
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  \n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Invalid choice. Please try again.\n",
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  9\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Invalid choice. Please try again.\n",
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  2\n",
      "Weight in kg:  -5\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Weight cannot be negative.\n",
      "\n",
      "=== Unit Converter ===\n",
      "1) Kilometers to Miles\n",
      "2) Kilograms to Pounds\n",
      "3) Celsius to Fahrenheit\n",
      "0) Exit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose:  0\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Thank you for using Unit Converter!\n"
     ]
    }
   ],
   "source": [
    "# Command-Line Unit Converter\n",
    "\n",
    "# Function to convert kilometers to miles\n",
    "def km_to_miles(km):\n",
    "    return km * 0.621371\n",
    "\n",
    "\n",
    "# Function to convert kilograms to pounds\n",
    "def kg_to_pounds(kg):\n",
    "    return kg * 2.20462\n",
    "\n",
    "\n",
    "# Function to convert Celsius to Fahrenheit\n",
    "def celsius_to_fahrenheit(celsius):\n",
    "    return (celsius * 9 / 5) + 32\n",
    "\n",
    "\n",
    "# Function to accept valid numerical input\n",
    "def get_number(message):\n",
    "    while True:\n",
    "        try:\n",
    "            number = float(input(message))\n",
    "\n",
    "            if not float(\"-inf\") < number < float(\"inf\"):\n",
    "                print(\"Please enter a finite number.\")\n",
    "                continue\n",
    "\n",
    "            return number\n",
    "\n",
    "        except ValueError:\n",
    "            print(\"That is not a number. Try again.\")\n",
    "\n",
    "\n",
    "# Main function\n",
    "def main():\n",
    "    while True:\n",
    "        print(\"\\n=== Unit Converter ===\")\n",
    "        print(\"1) Kilometers to Miles\")\n",
    "        print(\"2) Kilograms to Pounds\")\n",
    "        print(\"3) Celsius to Fahrenheit\")\n",
    "        print(\"0) Exit\")\n",
    "\n",
    "        choice = input(\"Choose: \").strip()\n",
    "\n",
    "        if choice == \"1\":\n",
    "            km = get_number(\"Distance in km: \")\n",
    "\n",
    "            if km < 0:\n",
    "                print(\"Distance cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = km_to_miles(km)\n",
    "            print(f\"{km:.2f} km = {result:.2f} miles\")\n",
    "\n",
    "        elif choice == \"2\":\n",
    "            kg = get_number(\"Weight in kg: \")\n",
    "\n",
    "            if kg < 0:\n",
    "                print(\"Weight cannot be negative.\")\n",
    "                continue\n",
    "\n",
    "            result = kg_to_pounds(kg)\n",
    "            print(f\"{kg:.2f} kg = {result:.2f} pounds\")\n",
    "\n",
    "        elif choice == \"3\":\n",
    "            celsius = get_number(\"Temperature in °C: \")\n",
    "            result = celsius_to_fahrenheit(celsius)\n",
    "            print(f\"{celsius:.2f} °C = {result:.2f} °F\")\n",
    "\n",
    "        elif choice == \"0\":\n",
    "            print(\"Thank you for using Unit Converter!\")\n",
    "            break\n",
    "\n",
    "        else:\n",
    "            print(\"Invalid choice. Please try again.\")\n",
    "\n",
    "\n",
    "# Run the program\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
