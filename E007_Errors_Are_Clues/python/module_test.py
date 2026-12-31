"""Module test: the Python you need for this course.

Write the missing lines, then run this file. It tells you which ones are right.
"pass" means "do nothing yet". Take it out when you write your own lines.
"""
import checker


# 1. Give back a greeting. greet("Ada") gives "Hello, Ada!"   (Episode 3)
def greet(name):
    pass


# 2. Give back "big" for more than 12 cakes, and "small" for the rest.   (Episode 4)
def size(cakes):
    pass


# 3. Add up every number from 1 to n. add_to(4) gives 10.   (Episode 4)
def add_to(n):
    pass


# 4. Count the even numbers in a list. count_even([1, 2, 4]) gives 2.   (Episode 5)
def count_even(numbers):
    pass


# 5. A tin that starts with 0 coins. put(5) adds five coins to it.   (Episode 6)
class Tin:
    def __init__(self):
        pass

    def put(self, coins):
        pass


checker.run(greet, size, add_to, count_even, Tin)
