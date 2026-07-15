class Student:
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = [] 
    def add_mark(self,mark):
        if mark < 0 or mark > 100:
            print("Error!! Invalid marks")
        else:
            self.marks.append(mark)
    def highest_mark(self):
        if self.marks == []:
            return "Error!! Please add the marks first"
        else:
            highest = self.marks[0]
            for i in self.marks:
                if i > highest:
                    highest = i
            return highest
    def lowest_mark(self):
        if self.marks == []:
            return "Error!! Please add the marks first"
        else:
            lowest = self.marks[0]
            for i in self.marks:
                if i < lowest:
                    lowest = i
            return lowest
    def average_marks(self):
        if self.marks == []:
            return "Error!! Please add the marks first"
        else:
            total = 0
            for i in self.marks:
                total += i
            return total/len(self.marks)
    def display(self):
        print("Name: ",self.name)
        print("Roll_no: ",self.roll_no)
        print("Marks: ",self.marks)
        print("Average: ",self.average_marks())
        print("Highest marks: ",self.highest_mark())
        print("Lowest marks: ",self.lowest_mark())
student1 = Student("piroplayer","21")
student1.add_mark(23)
student1.add_mark(99)
student1.add_mark(100)
student1.add_mark(-19)
student1.add_mark(50)
print(student1.highest_mark())
print(student1.lowest_mark())
print(student1.average_marks())
student1.display()