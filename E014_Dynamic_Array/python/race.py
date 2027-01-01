from time import perf_counter

from name_list import NameList

start = perf_counter()
ours = NameList()
for number in range(1_000_000):
    ours.add(number)
print("our list:", round(perf_counter() - start, 2), "seconds")

start = perf_counter()
names = []
for number in range(1_000_000):
    names.append(number)
print("Python's list:", round(perf_counter() - start, 2), "seconds")
