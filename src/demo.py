"""
Automated Demonstration Runner
------------------------------
This script demonstrates the calculator's operations programmatically,
without needing manual console input.
"""

from calculator import add, subtract, multiply, divide


def main():
    print("=" * 50)
    print("      CI/CD FUNDAMENTALS - AUTOMATED DEMO")
    print("=" * 50)

    # 1. Addition
    num1, num2 = 15.0, 7.5
    result_add = add(num1, num2)
    print(f"[DEMO] Addition:       {num1} + {num2} = {result_add}")

    # 2. Subtraction
    num1, num2 = 50.0, 22.0
    result_sub = subtract(num1, num2)
    print(f"[DEMO] Subtraction:    {num1} - {num2} = {result_sub}")

    # 3. Multiplication
    num1, num2 = 6.0, 7.0
    result_mul = multiply(num1, num2)
    print(f"[DEMO] Multiplication: {num1} * {num2} = {result_mul}")

    # 4. Safe Division
    num1, num2 = 100.0, 8.0
    result_div = divide(num1, num2)
    print(f"[DEMO] Division:       {num1} / {num2} = {result_div}")

    # 5. Handling Division by Zero Exception
    print("[DEMO] Testing error handling (Division by Zero)...")
    try:
        divide(10, 0)
    except ValueError as e:
        print(f"[DEMO] Caught Expected Error: '{e}'")

    print("=" * 50)
    print("Demo completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    main()
