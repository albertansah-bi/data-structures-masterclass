class Order:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes

    def add(self, more):
        self.cakes = self.cakes + more

ada = Order("Ada", 3)
ada.add(2)
print(ada.cakes)
