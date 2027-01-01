from name_list import NameList

row = NameList()
for name in ["Ada", "Ben", "Eva"]:
    row.add(name)

print(len(row))
print(row[2])
for name in row:
    print("Hello", name)
