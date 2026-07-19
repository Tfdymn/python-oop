class Employee:
    company = "Google"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display(self):
        print("Name =",self.name)
        print("Salary =",self.salary)
        print("Company =",Employee.company)
    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0
employee1 = Employee("alex",87000)
employee2 = Employee("Diablo",34823)
employee1.display()
employee2.display()
employee2.change_company("Microsoft")
employee2.display()
print(Employee.is_valid_salary(53345))
print(Employee.is_valid_salary(-3345))