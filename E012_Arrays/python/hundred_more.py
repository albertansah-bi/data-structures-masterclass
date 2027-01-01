for how_many in [1000, 10000]:
    places = 100
    moved = 0
    for names in range(how_many):
        if names == places:
            moved = moved + names
            places = places + 100
    print(how_many, "names:", moved, "moved,", moved / how_many, "for each name")
