 
# Question 3.1: Multi-Account Banking Application

class BankAccount:

    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, account_number, balance=0):
        self._account_number = account_number
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1

    # Static method to validate account number
    @staticmethod
    def validate_account(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transaction_history.append(
                f"Deposited: Rs.{amount}"
            )
            print("Amount deposited successfully.")
        else:
            print("Invalid amount.")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            self.transaction_history.append(
                f"Withdrawn: Rs.{amount}"
            )
            print("Withdrawal successful.")
        else:
            print("Insufficient balance. Overdraft not allowed.")

    # Transfer money
    def transfer(self, other_account, amount):
        if amount <= 0:
            print("Invalid transfer amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            other_account.__balance += amount

            self.transaction_history.append(
                f"Transferred: Rs.{amount}"
            )
            other_account.transaction_history.append(
                f"Received: Rs.{amount}"
            )

            print("Transfer successful.")
        else:
            print("Insufficient balance.")

    # Display balance
    def display_balance(self):
        print("Account Number:", self._account_number)
        print("Balance: Rs.", self.__balance)

    # Display transactions
    def display_history(self):
        print("\nTransaction History:")
        for transaction in self.transaction_history:
            print(transaction)

    # Class method to update interest rate
    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest rate updated to:", rate, "%")


# Main Program
accounts = {}

while True:

    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":
            acc_no = input("Enter 10-digit account number: ")

            if BankAccount.validate_account(acc_no):
                if acc_no not in accounts:
                    balance = float(input("Enter opening balance: "))
                    if balance < 0:
                        print("Opening balance cannot be negative.")
                    else:
                        accounts[acc_no] = BankAccount(acc_no, balance)
                        print("Account created successfully.")
                else:
                    print("Account already exists.")
            else:
                print("Invalid account number.")

        elif choice == "2":
            acc_no = input("Enter account number: ")
            if acc_no in accounts:
                amount = float(input("Enter amount: "))
                accounts[acc_no].deposit(amount)
            else:
                print("Account not found.")

        elif choice == "3":
            acc_no = input("Enter account number: ")
            if acc_no in accounts:
                amount = float(input("Enter amount: "))
                accounts[acc_no].withdraw(amount)
            else:
                print("Account not found.")

        elif choice == "4":
            sender = input("Enter sender account: ")
            receiver = input("Enter receiver account: ")

            if sender in accounts and receiver in accounts:
                amount = float(input("Enter transfer amount: "))
                accounts[sender].transfer(accounts[receiver], amount)
            else:
                print("Account not found.")

        elif choice == "5":
            acc_no = input("Enter account number: ")
            if acc_no in accounts:
                accounts[acc_no].display_balance()
            else:
                print("Account not found.")

        elif choice == "6":
            acc_no = input("Enter account number: ")
            if acc_no in accounts:
                accounts[acc_no].display_history()
            else:
                print("Account not found.")

        elif choice == "7":
            rate = float(input("Enter new interest rate: "))
            if rate >= 0:
                BankAccount.update_interest_rate(rate)
            else:
                print("Interest rate cannot be negative.")

        elif choice == "8":
            print("Total Accounts:", BankAccount.total_accounts)

        elif choice == "9":
            print("Thank you for using Banking System.")
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter a valid number.")
