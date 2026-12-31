def price(cakes):
    return cakes * 2

orders = [3, 12, 5]
total = 0
for cakes in orders:
    total = total + price(cakes)
    print(cakes, total)
print(total)
