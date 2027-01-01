from name_row import NameRow

row = NameRow(6)
for name in ["Ada", "Ben", "Eva", "Kim", "Leo"]:
    row.add(name)

row.delete(1)
print(row.boxes)
row.insert(0, "Zoe")
print(row.boxes)
