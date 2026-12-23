# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def show_balance(self):
#         print(f"Balance: {self.balance}")

# class SavingAccount(BankAccount):
#     pass


# account1 = SavingAccount("Mahesh", 10000)

# print(account1.name)
# account1.show_balance()

# ------------------------------------------

# class BankAccount:

#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

# class SavingAccount(BankAccount):

#     def __init__(self, name, balance, interest_rate):
#         super().__init__(name, balance)
#         self.interest_rate = interest_rate

# -------------------------------------------------

# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def show_balance(self):
#         print(f"Account Holder: {self.name}")
#         print(f"Balance: {self.balance}")
#         print(f"Interest Rate: {self.interest_rate}")
        

# class SavingAccount(BankAccount):
#     def __init__(self, name, balance, interest_rate):
#         super().__init__(name, balance)
#         self.interest_rate = interest_rate


# account1 = SavingAccount("Mahesh", 10000, 5)

# account1.show_balance()

# ---------------------------------------------------

# class BankAccount:

#     def account_type(self):
#         print("General Bank Account")

# class SavingAccount(BankAccount):

#     def account_type(self):
#         print("Saving Account")

# account1 = SavingAccount()

# account1.account_type()

# -------------------------------------------------

class SavingAccount:

    def account_type(self):
        print("Saving Account")

class CurrentAccount(SavingAccount):

    def account_type(self):
        print("Current Account")

account1 = SavingAccount()
account2 = CurrentAccount()

account1.account_type()
account2.account_type()

