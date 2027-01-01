from time import perf_counter
from contacts import make_contacts, jumble
from search import binary_search

names = jumble(make_contacts())

def walk(target):
    for index in range(len(names)):
        if names[index] == target:
            return index

start = perf_counter()
walk(names[-1])
print("one walk:", round(perf_counter() - start, 3), "seconds")

start = perf_counter()
names.sort()
print("sorting:", round(perf_counter() - start, 3), "seconds")

start = perf_counter()
for number in range(1000):
    binary_search(names, names[number * 1000])
print("a thousand searches:", round(perf_counter() - start, 3), "seconds")
