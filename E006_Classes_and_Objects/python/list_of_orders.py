class Order:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes

orders = [Order("Ada", 3), Order("Tom", 12), Order("Mia", 5)]
orders.pop(1)
for order in orders:
    print(f"{order.name} gets {order.cakes} cakes.")
