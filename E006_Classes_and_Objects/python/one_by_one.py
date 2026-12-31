class Order:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes
        self.next = None

ada = Order("Ada", 3)
tom = Order("Tom", 12)
mia = Order("Mia", 5)
ada.next = tom
tom.next = mia

current = ada
while current is not None:
    print(current.name)
    current = current.next
