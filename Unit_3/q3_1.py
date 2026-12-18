# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 3
# Question: 3.1
# Multi-Account Banking Application


class BankAccount:
    total_accounts = 0       # class variable
    interest_rate = 4.0      # class variable (percent)

    def __init__(self, acc_no, holder, balance=0.0):
        self._account_number = acc_no     # protected
        self.holder = holder
        self.__balance = balance          # private
        self.history = [f"Account opened with Rs.{balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited Rs.{amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:  # overdraft protection
            print("Insufficient balance! Overdraft not allowed.")
            self.history.append(f"Failed withdrawal of Rs.{amount:.2f} (insufficient funds)")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew Rs.{amount:.2f}")
        return True

    def transfer(self, other, amount):
        if amount <= 0:
            print("Transfer amount must be positive.")
            return False
        if amount > self.__balance:
            print("Insufficient balance for transfer.")
            return False
        self.__balance -= amount
        other._BankAccount__balance += amount
        self.history.append(f"Transferred Rs.{amount:.2f} to {other.account_number}")
        other.history.append(f"Received Rs.{amount:.2f} from {self.account_number}")
        return True

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.history.append(f"Interest of Rs.{interest:.2f} added")

    def show_history(self):
        print(f"\n--- History of {self.account_number} ({self.holder}) ---")
        for i, h in enumerate(self.history, 1):
            print(f"{i}. {h}")

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            print("Interest rate cannot be negative.")
            return
        cls.interest_rate = new_rate
        print(f"Bank interest rate updated to {new_rate}%")

    @staticmethod
    def validate_account_number(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6


accounts = {}


def read_float(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Please enter a valid number.")


def get_account(msg="Enter account number: "):
    acc_no = input(msg).strip()
    if acc_no not in accounts:
        print("Account not found.")
        return None
    return accounts[acc_no]


while True:
    print("\n===== BANK MENU =====")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check balance")
    print("6. Transaction history")
    print("7. Add interest to an account")
    print("8. Update bank interest rate")
    print("9. Bank summary")
    print("10. Exit")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        acc_no = input("Enter 6-digit account number: ").strip()
        if not BankAccount.validate_account_number(acc_no):
            print("Invalid account number! It must be exactly 6 digits.")
        elif acc_no in accounts:
            print("Account already exists.")
        else:
            name = input("Enter holder name: ")
            opening = read_float("Opening balance: ")
            if opening < 0:
                print("Opening balance cannot be negative.")
            else:
                accounts[acc_no] = BankAccount(acc_no, name, opening)
                print("Account created successfully.")
    elif choice == "2":
        acc = get_account()
        if acc and acc.deposit(read_float("Amount to deposit: ")):
            print("Deposit successful. Balance:", acc.get_balance())
    elif choice == "3":
        acc = get_account()
        if acc and acc.withdraw(read_float("Amount to withdraw: ")):
            print("Withdrawal successful. Balance:", acc.get_balance())
    elif choice == "4":
        src = get_account("From account number: ")
        dst = get_account("To account number: ")
        if src and dst:
            if src is dst:
                print("Cannot transfer to the same account.")
            elif src.transfer(dst, read_float("Amount to transfer: ")):
                print("Transfer successful.")
    elif choice == "5":
        acc = get_account()
        if acc:
            print(f"Balance of {acc.holder}: Rs.{acc.get_balance():.2f}")
    elif choice == "6":
        acc = get_account()
        if acc:
            acc.show_history()
    elif choice == "7":
        acc = get_account()
        if acc:
            acc.add_interest()
            print("Interest added. New balance:", round(acc.get_balance(), 2))
    elif choice == "8":
        BankAccount.update_interest_rate(read_float("Enter new interest rate (%): "))
    elif choice == "9":
        print("Total accounts:", BankAccount.total_accounts)
        print("Current interest rate:", BankAccount.interest_rate, "%")
    elif choice == "10":
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice.")
        continue