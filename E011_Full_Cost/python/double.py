places = 1
moved = 0
for names in range(1000):
    if names == places:
        moved = moved + names
        places = places * 2
print(moved, "names moved")
