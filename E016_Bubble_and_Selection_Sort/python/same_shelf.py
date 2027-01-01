shelf = ["Viv", "Ben", "Roy", "Ada", "Mia", "Tom", "Eva", "Sam",
         "Kim", "Uma", "Ida", "Noa", "Jon", "Pia", "Leo"]

names = shelf[:]
looks = 0
swaps = 0
for last in range(len(names) - 1, 0, -1):
    for i in range(last):
        looks = looks + 1
        if names[i] > names[i + 1]:
            names[i], names[i + 1] = names[i + 1], names[i]
            swaps = swaps + 1
print("bubble sort:", looks, "looks,", swaps, "swaps")

names = shelf[:]
looks = 0
swaps = 0
for place in range(len(names) - 1):
    smallest = place
    for i in range(place + 1, len(names)):
        looks = looks + 1
        if names[i] < names[smallest]:
            smallest = i
    if smallest != place:
        names[place], names[smallest] = names[smallest], names[place]
        swaps = swaps + 1
print("selection sort:", looks, "looks,", swaps, "swaps")
