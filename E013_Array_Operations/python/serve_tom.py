from name_row import NameRow

row = NameRow(8)
for name in ["Ada", "Ben", "Eva", "Kim", "Leo", "Mia", "Noa"]:
    row.add(name)

row.insert(4, "Tom")
print(row.boxes)

row.delete(2)
print(row.boxes)

print("Mia is at index", row.find("Mia"))
print("Zoe is at index", row.find("Zoe"))
