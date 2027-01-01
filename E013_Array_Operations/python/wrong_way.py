names = ["Ada", "Ben", "Eva", "Kim", "Leo", "Mia", "Noa", None]

for place in range(4, 7):
    names[place + 1] = names[place]
names[4] = "Tom"

print(names)
