from name_list import NameList

row = NameList()
for name in ["Ada", "Ben", "Eva", "Kim", "Tom", "Leo", "Mia", "Noa"]:
    row.add(name)
print(row.count, "names,", len(row.boxes), "places")

row.add("Zoe")
print(row.count, "names,", len(row.boxes), "places")
