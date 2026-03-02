# 🌡️ Time Machine Temperature Converter

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def main():
    print("⏳ Welcome to the Time Machine Temperature Converter!")
    print("1. Convert Celsius to Fahrenheit")
    print("2. Convert Fahrenheit to Celsius")

    choice = input("Choose an option (1 or 2): ")

    if choice == "1":
        try:
            c = float(input("Enter temperature in Celsius: "))
            result = celsius_to_fahrenheit(c)
            print(f"{c}°C = {result:.2f}°F")
        except ValueError:
            print("Invalid temperature input.")

    elif choice == "2":
        try:
            f = float(input("Enter temperature in Fahrenheit: "))
            result = fahrenheit_to_celsius(f)
            print(f"{f}°F = {result:.2f}°C")
        except ValueError:
            print("Invalid temperature input.")

    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()