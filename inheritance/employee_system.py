class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display(self):
        print("Name:",self.name)
        print("salary:",self.salary)
class Developer(Employee):
    def __init__(self, name, salary,Programming_language):
        super().__init__(name, salary)
        self.Programming_language = Programming_language
    def display(self):
        super().display()
        print("Programming Language: ",self.Programming_language)
       
class Manager(Employee):
    def __init__(self,name,salary,team_size):
        super().__init__(name,salary)
        self.team_size = team_size
    def display(self):
        super().display()
        print("Team size: ",self.team_size)
dev1 = Developer("sandy",10300,"python")
dev1.display()
manager1 = Manager("sundi",20000,5)
manager1.display()