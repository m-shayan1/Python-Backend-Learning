# Basic class and object example in Python

class Car:
    def __init__(self, brand, color, year):
        self.brand = brand
        self.color = color
        self.year = year

    def show_info(self):
        print(f"Car: {self.year} {self.color} {self.brand}")


car1 = Car("Toyota", "White", 2022)
car2 = Car("Honda", "Black", 2023)

car1.show_info()
car2.show_info()