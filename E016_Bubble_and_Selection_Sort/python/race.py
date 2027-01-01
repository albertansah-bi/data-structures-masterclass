import random
from time import perf_counter
from bubble import bubble_sort
from selection import selection_sort

def seconds(sort, numbers):
    row = numbers[:]
    start = perf_counter()
    sort(row)
    return round(perf_counter() - start, 4)

for size in [1000, 2000, 4000]:
    numbers = list(range(size))
    random.Random(1).shuffle(numbers)
    print(size, "numbers")
    print("  bubble sort:", seconds(bubble_sort, numbers), "seconds")
    print("  selection sort:", seconds(selection_sort, numbers), "seconds")
    print("  Python's sort:", seconds(list.sort, numbers), "seconds")
