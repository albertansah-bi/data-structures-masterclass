"""One year of sales from the robot's shop. The sales are made up.

You do not need to read this file. The other programs use the list called sales.
"""
import random


class Sale:
    def __init__(self, day, name, cakes):
        self.day = day        # 1 to 365
        self.name = name      # who bought the cakes
        self.cakes = cakes    # how many


NAMES = ["Ada", "Tom", "Mia", "Ben", "Zoe", "Sam", "Eva", "Leo", "Ivy", "Max",
         "Ana", "Dan", "Lily", "Omar", "Nina", "Kofi", "Ruth", "Hugo", "Amal", "Joe"]

random.seed(8)      # the same "random" sales every time
sales = []
for number in range(10000):
    day = int(random.random() * 365) + 1
    name = NAMES[int(random.random() * len(NAMES))]
    cakes = int(random.random() * 6) + 1
    sales.append(Sale(day, name, cakes))
