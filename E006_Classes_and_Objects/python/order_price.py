class Order:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes

    def price(self):
        return self.cakes * 2

ada = Order("Ada", 3)
tom = Order("Tom", 12)
print(ada.price())
print(tom.price())
