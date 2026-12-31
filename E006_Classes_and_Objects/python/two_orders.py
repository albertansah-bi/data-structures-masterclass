class Order:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes

ada = Order("Ada", 3)
tom = Order("Tom", 12)
tom.cakes = 10
print(ada.cakes)
print(tom.cakes)
