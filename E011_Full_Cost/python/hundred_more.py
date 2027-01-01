how_many = 1000      # try 10000, and then 100000

places = 100
moved = 0
for names in range(how_many):
    if names == places:
        moved = moved + names
        places = places + 100
print(how_many, "names in the book,", moved, "names moved")
