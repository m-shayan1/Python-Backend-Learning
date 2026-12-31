# Simple shopping cart using classes

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity=1):
        self.items.append((product, quantity))
        print(f"Added {quantity} x {product.name}")

    def total(self):
        return sum(p.price * q for p, q in self.items)

    def show(self):
        print("\nYour Cart:")
        for p, q in self.items:
            print(f"- {p.name} x {q} = {p.price * q}")
        print("Total:", self.total())


cart = Cart()
cart.add(Product("Keyboard", 2500))
cart.add(Product("Mouse", 1200), 2)
cart.show()