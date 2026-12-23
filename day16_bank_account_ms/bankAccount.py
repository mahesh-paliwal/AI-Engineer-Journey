class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def show_balance(self):
        print(f"Account Holder: {self.name}")
        print(f"Balance: {self.__balance}")

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0")
            return
    
        self.__balance += amount

        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0")
            return
        
        if amount <= self.__balance:
            self.__balance -= amount

            print(f"Withdraw: {amount}")

        else:
            print(f"Insufficient Balance")


account1 = BankAccount("Mahesh", 10000)

account1.deposit(2000)
account1.withdraw(3000)
account1.show_balance()

# ---------------------------------------------------------------


# class BankAccount:

#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance

#     def show_balance(self):
#         print(f"Account Holder: {self.name}")
#         print(f"Balance: {self.__balance}")

#     def deposit(self, amount):
#         if amount <= 0:
#             print("Amount must be greater than 0")
#             return
    
#         self.__balance += amount

#         print(f"Deposited: {amount}")

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Amount must be greater than 0")
#             return
        
#         if amount <= self.__balance:
#             self.__balance -= amount

#             print(f"Withdraw: {amount}")

#         else:
#             print(f"Insufficient Balance")


# account1 = BankAccount("Mahesh", 10000)

# account1.deposit(-500)
# account1.withdraw(0)
# account1.withdraw(15000)
# account1.show_balance()