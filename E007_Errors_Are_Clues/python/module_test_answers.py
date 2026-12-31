"""Module test answers: the Python you need for this course.

Our answers. Try the test yourself first.
There is more than one good way to write each one.
"""
import checker


# 1. Give back a greeting. greet("Ada") gives "Hello, Ada!"   (Episode 3)
def greet(name):
    return f"Hello, {name}!"


# 2. Give back "big" for more than 12 cakes, and "small" for the rest.   (Episode 4)
def size(cakes):
    if cakes > 12:
        return "big"
    return "small"


# 3. Add up every number from 1 to n. add_to(4) gives 10.   (Episode 4)
def add_to(n):
    total = 0
    for number in range(1, n + 1):
        total = total + number
    return total


# 4. Count the even numbers in a list. count_even([1, 2, 4]) gives 2.   (Episode 5)
def count_even(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 0:
            count = count + 1
    return count


# 5. A tin that starts with 0 coins. put(5) adds five coins to it.   (Episode 6)
class Tin:
    def __init__(self):
        self.coins = 0

    def put(self, coins):
        self.coins = self.coins + coins


checker.run(greet, size, add_to, count_even, Tin)
