class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
        self.transactions = []

    def show_balance(self):
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: {self.__balance}")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

            self.transactions.append(f"Deposited: {amount}")

            print(f"Deposited Successfully: {amount}")
            print(f"Updated Balance: {self.__balance}")
            
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount")

        elif amount > self.__balance:
            print("Insufficient Balance")

        else:
            self.__balance -= amount

            self.transactions.append(f"Withdraw: {amount}")

            print(f"Withdraw Successfully: {amount}")
            print(f"Updated Balance: {self.__balance}")

    def show_transactions(self):
        if len(self.transactions) == 0:   # if not self.transactions:
            print("No Transactions Found")
        else:
            print("Transaction History:")

            for transaction in self.transactions:
                print(transaction)


acc1 = BankAccount("Mahesh", 10000)
acc1.show_balance()

acc1.deposit(2000)
acc1.withdraw(3000)
acc1.deposit(0)
acc1.withdraw(-500)
acc1.withdraw(50000)



print("Transactions:", acc1.transactions)

print("------------------")

acc1.show_transactions()

