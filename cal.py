
# Interactive Calculator and Unit Converter

# Function 1: Arithmetic Calculator
def calculator():
    print("\n--- ARITHMETIC CALCULATOR ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")

    try:
        choice = int(input("Enter your choice: "))

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", num1 + num2)

        elif choice == 2:
            print("Result:", num1 - num2)

        elif choice == 3:
            print("Result:", num1 * num2)

        elif choice == 4:
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                print("Result:", num1 / num2)

        elif choice == 5:
            if num2 == 0:
                print("Error: Modulus by zero is not allowed.")
            else:
                print("Result:", num1 % num2)

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid numbers!")


# Function 2: Currency Converter
def currency_converter():

    print("\n--- CURRENCY CONVERTER ---")

    # Sample exchange rates relative to INR
    rates = {
        "INR": 1.0,
        "USD": 0.0117,
        "EUR": 0.0108,
        "GBP": 0.0092
    }

    print("Available currencies: INR, USD, EUR, GBP")

    from_currency = input("Convert from: ").upper()
    to_currency = input("Convert to: ").upper()

    try:
        amount = float(input("Enter amount: "))

        if from_currency not in rates or to_currency not in rates:
            print("Invalid currency!")
            return

        if amount < 0:
            print("Amount cannot be negative!")
            return

        # Convert source currency into INR
        amount_in_inr = amount / rates[from_currency]

        # Convert INR into target currency
        result = amount_in_inr * rates[to_currency]

        print(f"Converted Amount: {result:.2f} {to_currency}")

    except ValueError:
        print("Please enter a valid amount!")


# Function 3: Length Converter
def length_converter():

    print("\n--- LENGTH CONVERTER ---")

    print("1. Meter to Kilometer")
    print("2. Kilometer to Meter")
    print("3. Meter to Centimeter")
    print("4. Centimeter to Meter")

    try:
        choice = int(input("Enter your choice: "))
        value = float(input("Enter value: "))

        if value < 0:
            print("Value cannot be negative!")
            return

        if choice == 1:
            result = value / 1000
            print("Result:", result, "km")

        elif choice == 2:
            result = value * 1000
            print("Result:", result, "m")

        elif choice == 3:
            result = value * 100
            print("Result:", result, "cm")

        elif choice == 4:
            result = value / 100
            print("Result:", result, "m")

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid input!")


# Function 4: Weight Converter
def weight_converter():

    print("\n--- WEIGHT CONVERTER ---")

    print("1. Kilogram to Gram")
    print("2. Gram to Kilogram")
    print("3. Kilogram to Pound")
    print("4. Pound to Kilogram")

    try:
        choice = int(input("Enter your choice: "))
        value = float(input("Enter value: "))

        if value < 0:
            print("Value cannot be negative!")
            return

        if choice == 1:
            result = value * 1000
            print("Result:", result, "grams")

        elif choice == 2:
            result = value / 1000
            print("Result:", result, "kg")

        elif choice == 3:
            result = value * 2.20462
            print("Result:", result, "pounds")

        elif choice == 4:
            result = value / 2.20462
            print("Result:", result, "kg")

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid input!")


# Function 5: Temperature Converter
def temperature_converter():

    print("\n--- TEMPERATURE CONVERTER ---")

    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    try:
        choice = int(input("Enter your choice: "))
        value = float(input("Enter temperature: "))

        if choice == 1:
            result = (value * 9/5) + 32
            print("Result:", round(result, 2), "°F")

        elif choice == 2:
            result = (value - 32) * 5/9
            print("Result:", round(result, 2), "°C")

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid input!")


# Main Menu
def main():

    while True:

        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print("================================")

        print("1. Arithmetic Calculator")
        print("2. Currency Converter")
        print("3. Length Converter")
        print("4. Weight Converter")
        print("5. Temperature Converter")
        print("6. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                calculator()

            elif choice == 2:
                currency_converter()

            elif choice == 3:
                length_converter()

            elif choice == 4:
                weight_converter()

            elif choice == 5:
                temperature_converter()

            elif choice == 6:
                print("Thank you for using the calculator!")
                break

            else:
                print("Invalid choice! Select between 1 and 6.")

        except ValueError:
            print("Please enter a valid menu number!")


# Start the program
if __name__ == "__main__":
    main()
