class shopping_cart:
    def __init__(self,owner):
        self.owner = owner
        self.cart = {}
    def add_item(self,item,price):
        if price > 0:
            self.cart[item] = price
        else:
            print(f"Error!! Price of {item} must be more than zero")
    def total_price(self):
        total_price = 0
        for item in self.cart:
            total_price += self.cart[item]
        return total_price
    def display(self):
        for item in self.cart:
            print(f"{item}: {self.cart[item]}")
        print("Total price: ",self.total_price())
        print("Total item: ",len(self.cart))
    def remove_item(self,item): 
        if item in self.cart:
            self.cart.pop(item)
        else:
            print("Error!! Item doesn't exist in the cart")
    
cart1 = shopping_cart("diablo")
cart1.add_item("Laptop",50000)
cart1.add_item("Mouse",5000)
cart1.add_item("keyboard",10000)
cart1.add_item("huihui",0)
cart1.display()
cart1.remove_item("Mouse")
cart1.display()