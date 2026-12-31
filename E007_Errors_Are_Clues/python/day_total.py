def price(cakes):
    if cakes >= 10:
        return cakes * 2 - 1
    return cakes * 2

def day_total(orders):
    total = 0
    for cakes in orders:
        total = total + price(cakes)
    return total

assert price(9) == 18
assert price(10) == 19
assert price(11) == 21
assert day_total([]) == 0
assert day_total([3]) == 6
assert day_total([3, 12, 5]) == 39
print("All tests pass.")
print(day_total([3, 12, 5]))
