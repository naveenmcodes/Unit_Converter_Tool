def length_converter():
    print("\n1. Kilometers to Meters")
    print("2. Meters to Kilometers")

    choice = input("Enter choice: ")

    if choice == "1":
        km = float(input("Enter kilometers: "))
        print(f"Result: {km * 1000} meters")

    elif choice == "2":
        meters = float(input("Enter meters: "))
        print(f"Result: {meters / 1000} kilometers")

    else:
        print("Invalid choice")


def weight_converter():
    print("\n1. Kilograms to Grams")
    print("2. Grams to Kilograms")

    choice = input("Enter choice: ")

    if choice == "1":
        kg = float(input("Enter kilograms: "))
        print(f"Result: {kg * 1000} grams")

    elif choice == "2":
        grams = float(input("Enter grams: "))
        print(f"Result: {grams / 1000} kilograms")

    else:
        print("Invalid choice")


def temperature_converter():
    print("\n1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Enter choice: ")

    if choice == "1":
        celsius = float(input("Enter Celsius: "))
        fahrenheit = (celsius * 9 / 5) + 32
        print(f"Result: {fahrenheit:.2f} °F")

    elif choice == "2":
        fahrenheit = float(input("Enter Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5 / 9
        print(f"Result: {celsius:.2f} °C")

    else:
        print("Invalid choice")


while True:

    print("\n===== UNIT CONVERTER =====")
    print("1. Length Converter")
    print("2. Weight Converter")
    print("3. Temperature Converter")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        length_converter()

    elif choice == "2":
        weight_converter()

    elif choice == "3":
        temperature_converter()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")