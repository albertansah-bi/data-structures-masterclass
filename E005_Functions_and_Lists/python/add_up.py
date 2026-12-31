def add_up(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

print(add_up([6, 12, 5, 4]))
print(add_up([2, 2, 1]))
