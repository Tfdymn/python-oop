class ATM:
    def __init__(self,owner):
        self.owner = owner
        self.balance = 0
        self.transaction = 0
        self.current_transaction = None
    def check_balance(self):
        return self.balance
    def deposit(self,Amount):
        if Amount > 0:
            self.balance += Amount
            self.transaction += 1
            self.current_transaction = f"Deposited Rs {Amount}"
        else:
            print("Error!! Invalid Amount")
    def withdraw(self,Amount):
        if Amount > self.check_balance():
            print("Error!! You don't have enough money")   
        elif Amount <= 0:
            print("Error!! Invalid Amount")
        else:
            self.balance -= Amount
            self.transaction += 1
            self.current_transaction = f"Withdraw Rs {Amount}"
    def last_transaction(self):
        print(self.current_transaction)
    def successful_transactions(self):
        print(self.transaction)
account1 = ATM("diablo")
print(account1.check_balance())
account1.deposit(5000)
print(account1.check_balance())
account1.withdraw(4000)
account1.deposit(1)
print(account1.check_balance())
account1.last_transaction()
account1.successful_transactions()