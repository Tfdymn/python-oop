class BankAccount:
    def __init__(self,owner):
        self.owner = owner
        self.balance = 0
    def check_balance(self):
        print("Current balance:",self.balance)
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"Successfully deposited Rs {amount}")
        else:
            print("Invalid Amount")
class SavingsAccount(BankAccount):
    def withdraw(self,amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Successfully withdrawed Rs {amount}")
        else:
            print("Error!! cannot withdraw negative amount or more than balance")
class CurrentAccount(BankAccount):
    def withdraw(self,amount):
        if self.balance - amount >= -5000 and amount > 0:
            self.balance -= amount
            print(f"Successfully withdrew Rs {amount}")
        else:
            print("Error!! Amount can't be negaive and can only withdraw up to Rs 5000 below zero")
account1 = SavingsAccount("leonardo Da vinci")
account2 = CurrentAccount("Modi ji")
account1.check_balance()
account1.withdraw(200)
account1.deposit(5000)
account1.check_balance()
account1.withdraw(5000)
account1.check_balance()

account2.check_balance()
account2.withdraw(6000)
account2.deposit(5000)
account2.check_balance()
account2.withdraw(10000)
account2.check_balance()

accounts = [account1,account2]
for account in accounts:
    account.withdraw(-6)