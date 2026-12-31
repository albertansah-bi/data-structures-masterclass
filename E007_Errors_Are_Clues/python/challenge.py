def average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)

assert average([4, 6]) == 5
assert average([3, 12, 6]) == 7
print("All tests pass.")
