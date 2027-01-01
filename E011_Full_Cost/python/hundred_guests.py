places = 1
moved = 0
for names in range(100):
    if names == places:
        moved = moved + names
        places = places * 2
print(places, "places,", moved, "names moved")
