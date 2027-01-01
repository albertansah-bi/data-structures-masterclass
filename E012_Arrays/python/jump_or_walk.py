from array import array
from timeit import timeit

boxes = array("q", range(10_000_000))


def jump(index):
    return boxes[index]


def walk(value):
    for index in range(len(boxes)):
        if boxes[index] == value:
            return index


for index in [0, 200, 9_999_999]:
    seconds = timeit(lambda: jump(index), number=1_000_000) / 1_000_000
    print("jump to box", index, "-", round(seconds * 1_000_000_000), "billionths of a second")

seconds = timeit(lambda: walk(9_999_999), number=1)
print("walk to the last box -", round(seconds, 2), "seconds")
