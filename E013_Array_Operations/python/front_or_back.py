from time import perf_counter

from name_row import NameRow

row = NameRow(1_000_002)
for number in range(1_000_000):
    row.add(number)

start = perf_counter()
row.add("Tom")
print("at the back:", round((perf_counter() - start) * 1_000_000), "millionths of a second")

start = perf_counter()
row.insert(0, "Tom")
print("at the front:", round((perf_counter() - start) * 1_000_000), "millionths of a second")
