def ask_order(name):
    cakes = int(input(f"How many cakes, {name}? "))
    while cakes < 1 or cakes > 12:
        print("Please choose from 1 to 12.")
        cakes = int(input(f"How many cakes, {name}? "))
    return cakes


def add_up(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total


names = ["Ada", "Tom", "Mia"]
orders = []
for name in names:
    order = ask_order(name)
    orders.append(order)

print(orders)
print(f"Cakes to bake: {add_up(orders)}")
