from time import perf_counter

start = perf_counter()
names = []
for number in range(100_000):
    names.append(number)
print("always at the back:", round(perf_counter() - start, 3), "seconds")

start = perf_counter()
names = []
for number in range(100_000):
    names.insert(0, number)
print("always at the front:", round(perf_counter() - start, 3), "seconds")
