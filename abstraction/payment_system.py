from abc import ABC, abstractmethod
class PaymentMethod(ABC):
    def pay(self,amount):
        if amount <= 0:
            print("Invalid amount")
            return
        self.payment_method(amount)
    @abstractmethod
    def payment_method(self,amount):
        pass
        
class CreditCardPayment(PaymentMethod):
    def payment_method(self, amount):
        print(f"Rs {amount} paid using Credit Card")
class UPIPayment(PaymentMethod):
    def payment_method(self, amount):
        print(f"Rs {amount} paid using UPI")  
class PayPalPayment(PaymentMethod):
    def payment_method(self, amount):
        print(f"Rs {amount} paid using Paypal")
creditcard = CreditCardPayment()
upi = UPIPayment()
paypal = PayPalPayment()
creditcard.pay(5000) 
upi.pay(-323)       
paypal.pay(9889)
        