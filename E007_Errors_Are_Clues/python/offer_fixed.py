def price(cakes):
    if cakes >= 10:
        return cakes * 2 - 1
    return cakes * 2

assert price(3) == 6
assert price(12) == 23
assert price(10) == 19
print("All tests pass.")
