# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 2
# Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

total_operations = 0  # global variable


def count_op():
    global total_operations
    total_operations += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def recursive_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + recursive_sum(lst[1:])


def binary_search(lst, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    else:
        return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    count_op()
    return f"{greeting}, {name}{punctuation}"


def final_price(price, tax_percent=5, discount_percent=0):
    count_op()
    discount = price * discount_percent / 100
    taxable = price - discount
    return taxable + taxable * tax_percent / 100


def scope_demo():
    count_op()
    x = "local value"  # local variable
    print("  Inside function, x =", x)
    print("  Inside function, global total_operations =", total_operations)


# ---------- Input helpers ----------
def read_int(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("  Please enter a valid integer.")


def read_list(msg):
    while True:
        try:
            return [int(x) for x in input(msg).split()]
        except ValueError:
            print("  Enter integers separated by spaces.")


# ---------- Menu actions ----------
def recursion_menu():
    print("\n  a) Fibonacci   b) Factorial   c) List sum   d) Binary search")
    ch = input("  Choose (a/b/c/d): ").lower()
    if ch == "a":
        n = read_int("  How many terms? ")
        if n < 0:
            print("  Must be 0 or more.")
            return
        print("  Fibonacci:", [fibonacci(i) for i in range(n)])
        count_op()
    elif ch == "b":
        n = read_int("  Enter n: ")
        if n < 0:
            print("  Factorial is not defined for negatives.")
            return
        print(f"  {n}! =", factorial(n))
        count_op()
    elif ch == "c":
        lst = read_list("  Enter numbers (space separated): ")
        print("  Sum =", recursive_sum(lst))
        count_op()
    elif ch == "d":
        lst = sorted(read_list("  Enter numbers (space separated): "))
        target = read_int("  Number to search: ")
        pos = binary_search(lst, target, 0, len(lst) - 1)
        print("  Sorted list:", lst)
        if pos == -1:
            print("  Not found.")
        else:
            print(f"  Found at index {pos}.")
        count_op()
    else:
        print("  Invalid choice.")


def arguments_menu():
    print("\n  Default arguments:")
    print("  ", greet("Jaya"))
    print("  Keyword arguments:")
    print("  ", greet(punctuation=".", name="Rahul", greeting="Good morning"))
    price = 1000
    print(f"  Price {price} (default tax 5%):", final_price(price))
    print(f"  Price {price} (tax=18, discount=10):",
          final_price(price, discount_percent=10, tax_percent=18))
    print("\n  Scope demo:")
    scope_demo()
    print("  Total operations so far:", total_operations)


def pipeline_menu():
    nums = read_list("\n  Enter numbers (can include negatives): ")
    cleaned = list(filter(lambda x: x >= 0, nums))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    print("  Original          :", nums)
    print("  After removing -ve:", cleaned)
    print("  Even numbers      :", evens)
    print("  With 10% discount :", discounted)
    print("  Squared values    :", squared)
    count_op()


# ---------- Main ----------
while True:
    print("\n===== TOOLKIT MENU =====")
    print("1. Recursive functions")
    print("2. Arguments & scope demo")
    print("3. Data pipeline (lambda/filter/map)")
    print("4. Show total operations")
    print("5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        recursion_menu()
    elif choice == "2":
        arguments_menu()
    elif choice == "3":
        pipeline_menu()
    elif choice == "4":
        print("Total operations executed:", total_operations)
    elif choice == "5":
        print("Goodbye! Total operations:", total_operations)
        break
    else:
        print("Invalid choice, try again.")
        continue