# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def show_balance(self):
#         print(self.__balance)

# account1 = BankAccount(5000)

# account1.show_balance()

# -----------------------------------------------

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print(self.__balance)

account1 = BankAccount(10000)

account1.show_balance()