from name_list import NameList

row = NameList()
for number in range(9):
    row.add(number)
print(len(row), "names,", len(row.boxes), "places")

while len(row.boxes) == 16:
    row.pop()
print(len(row), "names,", len(row.boxes), "places")
