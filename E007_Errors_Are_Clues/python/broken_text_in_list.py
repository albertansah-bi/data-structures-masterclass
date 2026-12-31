def add_up(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total

orders = [3, 12, "5"]
print(add_up(orders))
