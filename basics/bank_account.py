class BankAccount:
    def __init__(self,owner):
        self.owner = owner
        self.balance = 0
    def  check_balance(self):
        print(self.balance)
    def deposit(self,amount):
        if 0 < amount <= 100000:
            self.balance += amount
        else:
            print("Error!! Invalid Amount; You can't add 0, negative or more than 100000")
    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.balance:
            print("Not enough balance")
        else:
            self.balance -= amount
Account1 = BankAccount("gupta") 
Account1.deposit(5000) 
Account1.check_balance()  
Account1.withdraw(500)
Account1.check_balance()