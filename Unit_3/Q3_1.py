# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 3
# Question Number: 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, account_number, name, balance):

        self.account_number = account_number
        self.name = name
        self.__balance = balance

        self.transaction_history = []

        BankAccount.total_accounts += 1

    # Deposit money
    def deposit(self, amount):

        if amount <= 0:
            print("Invalid amount!")
            return

        self.__balance += amount

        self.transaction_history.append(
            "Deposited: " + str(amount)
        )

        print("Deposit successful!")

    # Withdraw money
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid amount!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount

        self.transaction_history.append(
            "Withdrawn: " + str(amount)
        )

        print("Withdrawal successful!")

    # Display balance
    def show_balance(self):

        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.__balance)

    # Transfer money
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Invalid amount!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            "Transferred: " + str(amount)
        )

        receiver.transaction_history.append(
            "Received: " + str(amount)
        )

        print("Transfer successful!")

    # Display transaction history
    def show_history(self):

        print("\nTransaction History:")

        if not self.transaction_history:
            print("No transactions found.")

        for transaction in self.transaction_history:
            print(transaction)

    # Class method
    @classmethod
    def update_interest_rate(cls, rate):

        cls.interest_rate = rate

        print("Interest rate updated:", rate, "%")

    # Static method
    @staticmethod
    def validate_account(account_number):

        return len(account_number) == 10 and account_number.isdigit()


# Create bank accounts
account1 = BankAccount("1234567890", "Rahul", 5000)
account2 = BankAccount("9876543210", "Amit", 3000)


# Main menu
while True:

    print("\n===== BANKING APPLICATION =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Transfer Money")
    print("5. Transaction History")
    print("6. Update Interest Rate")
    print("7. Total Accounts")
    print("8. Validate Account")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        amount = float(input("Enter amount: "))
        account1.deposit(amount)

    elif choice == "2":

        amount = float(input("Enter amount: "))
        account1.withdraw(amount)

    elif choice == "3":

        account1.show_balance()

    elif choice == "4":

        amount = float(input("Enter amount: "))
        account1.transfer(account2, amount)

    elif choice == "5":

        account1.show_history()

    elif choice == "6":

        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest_rate(rate)

    elif choice == "7":

        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "8":

        number = input("Enter account number: ")

        if BankAccount.validate_account(number):
            print("Valid Account Number")
        else:
            print("Invalid Account Number")

    elif choice == "9":

        print("Thank you for using banking application!")
        break

    else:

        print("Invalid choice!")