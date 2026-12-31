def average(numbers):
    if len(numbers) == 0:
        return None
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)

print(average([4, 6]))
print(average([]))
