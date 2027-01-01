import sys

def places(names):
    return (sys.getsizeof(names) - sys.getsizeof([])) // 8

names = []
for number in range(17):
    names.append(number)
print(len(names), "names,", places(names), "places")

while len(names) > 10:
    names.pop()
    print(len(names), "names,", places(names), "places")
