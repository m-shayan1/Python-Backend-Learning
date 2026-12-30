# Employee salary practice with inheritance and method overriding

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_salary(self):
        return self.salary * 12

    def show(self):
        print(f"{self.name} earns {self.yearly_salary()} per year")


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def yearly_salary(self):
        return super().yearly_salary() + self.bonus


emp = Employee("Ali", 50000)
mgr = Manager("Sara", 80000, 100000)

emp.show()
mgr.show()
