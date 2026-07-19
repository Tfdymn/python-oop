class Employee:
    company = "Google"
    def __init__(self,name,salary):
        self.name = name
        self._salary = 0
        self.salary = salary
    def display(self):
        print("Name =",self.name)
        print("Salary =",self._salary)
        print("Company =",Employee.company)
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self,new_salary):
        if new_salary > 0:
            self._salary = new_salary
        else:
            print("Invalid salary")
    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0
employee1 = Employee("alex",-87000)
employee2 = Employee("Diablo",34823)
employee1.display()
employee2.display()
employee2.change_company("Microsoft")
employee2.display()
print(Employee.is_valid_salary(53345))
print(Employee.is_valid_salary(-3345))
employee1.salary = 839363
employee1.display()
employee1.salary = -839363
employee1.display()