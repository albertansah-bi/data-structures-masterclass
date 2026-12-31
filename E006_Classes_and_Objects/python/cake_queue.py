class Order:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes
        self.next = None

    def price(self):
        return self.cakes * 2

    def show(self):
        print(f"{self.name}: {self.cakes} cakes, {self.price()} coins")


def show_queue(first):
    current = first
    while current is not None:
        current.show()
        current = current.next


ada = Order("Ada", 3)
tom = Order("Tom", 12)
mia = Order("Mia", 5)
ada.next = tom
tom.next = mia

show_queue(ada)
print("Tom cancels.")
ada.next = mia
show_queue(ada)
