# Student class to practice lists inside OOP

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def show_result(self):
        avg = self.average()
        print(f"Student: {self.name} | Average: {avg:.2f}")


s1 = Student("Bilal", [78, 85, 90])
s2 = Student("Ayesha", [92, 88, 95])

s1.show_result()
s2.show_result()