# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 2
# Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""
    pass


history = []
attempts = 0
successes = 0


def read_number(msg):
    return float(input(msg))  # ValueError handled by caller


def calculate(choice):
    if choice in ("1", "2", "3", "4", "5"):
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        if choice == "1":
            return f"{a} + {b}", a + b
        elif choice == "2":
            return f"{a} - {b}", a - b
        elif choice == "3":
            return f"{a} * {b}", a * b
        elif choice == "4":
            return f"{a} / {b}", a / b          # ZeroDivisionError
        else:
            return f"{a} ^ {b}", math.pow(a, b)  # OverflowError possible
    elif choice == "6":
        a = read_number("Enter number: ")
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return f"sqrt({a})", math.sqrt(a)
    elif choice == "7":
        a = read_number("Enter number: ")
        return f"log({a})", math.log(a)          # ValueError if a <= 0
    elif choice in ("8", "9", "10"):
        deg = read_number("Enter angle in degrees: ")
        rad = math.radians(deg)
        if choice == "8":
            return f"sin({deg})", math.sin(rad)
        elif choice == "9":
            return f"cos({deg})", math.cos(rad)
        else:
            return f"tan({deg})", math.tan(rad)
    else:
        raise KeyError("Invalid menu choice")


def show_menu():
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print(" 1. Add          2. Subtract     3. Multiply")
    print(" 4. Divide       5. Power        6. Square root")
    print(" 7. Logarithm    8. sin          9. cos")
    print("10. tan         11. Show history 12. Exit")


while True:
    show_menu()
    choice = input("Enter choice: ").strip()

    if choice == "12":
        print("Calculator closed. Total valid calculations:", len(history))
        break
    if choice == "11":
        if not history:
            print("History is empty.")
        else:
            print("\n--- History ---")
            for i, item in enumerate(history, 1):
                print(f"{i}. {item['expression']} = {item['result']}")
        continue

    attempts += 1
    try:
        expression, result = calculate(choice)
    except NegativeSqrtError as e:
        print("Error:", e)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large to compute.")
    except ValueError:
        print("Error: Invalid input or math domain error (e.g. log of 0/negative).")
    except KeyError:
        print("Error: Please choose a number from 1 to 12.")
    else:
        successes += 1
        history.append({"expression": expression, "result": result})
        print(f"Result: {expression} = {result}")
    finally:
        print(f"[Audit] Attempts: {attempts} | Successful: {successes} | Failed: {attempts - successes}")