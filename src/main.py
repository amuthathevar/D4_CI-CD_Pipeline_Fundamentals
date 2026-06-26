"""
Interactive Calculator Runner
-----------------------------
This script provides a simple command-line interface (CLI) to run the calculator.
"""

import sys
from calculator import add, subtract, multiply, divide


def show_menu():
    print("\n" + "=" * 40)
    print("      CI/CD FUNDAMENTALS CALCULATOR")
    print("=" * 40)
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")
    print("=" * 40)


def main():
    while True:
        show_menu()
        choice = input("Enter choice (1-5): ").strip()

        if choice == '5':
            print("\nGoodbye! Happy learning!")
            sys.exit(0)

        if choice not in ['1', '2', '3', '4']:
            print("\n[ERROR] Invalid choice! Please select 1, 2, 3, 4, or 5.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("\n[ERROR] Invalid input! Please enter numbers only.")
            continue

        try:
            if choice == '1':
                result = add(num1, num2)
                operation = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operation = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = "*"
            elif choice == '4':
                result = divide(num1, num2)
                operation = "/"

            print(f"\n[SUCCESS] Result: {num1} {operation} {num2} = {result}")

        except ValueError as e:
            # Handles errors like division by zero
            print(f"\n[ERROR] {e}")


if __name__ == "__main__":
    main()
