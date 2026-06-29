

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


def calculator():
    print("=" * 35)
    print("      SIMPLE CALCULATOR")
    print("=" * 35)

    while True:
        try:
            # Taking input from user
            num1 = float(input("\nEnter First Number : "))
            num2 = float(input("Enter Second Number: "))

            # Display operations
            print("\nChoose Operation")
            print("1. Addition (+)")
            print("2. Subtraction (-)")
            print("3. Multiplication (*)")
            print("4. Division (/)")

            choice = input("Enter your choice (1-4): ")

            # Perform calculation
            if choice == "1":
                result = add(num1, num2)
                operator = "+"

            elif choice == "2":
                result = subtract(num1, num2)
                operator = "-"

            elif choice == "3":
                result = multiply(num1, num2)
                operator = "*"

            elif choice == "4":
                result = divide(num1, num2)
                operator = "/"

            else:
                print("Invalid Choice! Please select between 1 and 4.")
                continue

            print("\n----------------------------")
            print(f"Result: {num1} {operator} {num2} = {result}")
            print("----------------------------")

            # Continue or Exit
            again = input("\nDo you want another calculation? (y/n): ").lower()

            if again != "y":
                print("\nThank you for using the Calculator!")
                break

        except ValueError:
            print("\nInvalid Input! Please enter numeric values only.")


# Program Starts Here
calculator()