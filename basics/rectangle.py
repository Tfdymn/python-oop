class Rectangle:
    def __init__(self,length,width):
        if length > 0 and width > 0:
            self.length = length
            self.width = width
        else:
            self.length = 0
            self.width = 0
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2*(self.length + self.width)
    def square(self):
        return self.length == self.width
    def resize(self,length,width):
        if length > 0 and width > 0:
            self.length = length
            self.width = width
        else:
            self.length = 0
            self.width = 0
    def display(self):
        print("Length:",self.length)
        print("width:",self.width)
        print("area:",self.area())
        print("perimeter:",self.perimeter())
        print("Square:",self.square())
r = Rectangle(10,5)

r.display()

r.resize(6,6)

r.display()