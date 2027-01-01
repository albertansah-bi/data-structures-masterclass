shelf = ["Kim", "Eva", "Tom", "Ben"]
for last in range(len(shelf) - 1, 0, -1):
    for i in range(last):
        if shelf[i] > shelf[i + 1]:
            shelf[i], shelf[i + 1] = shelf[i + 1], shelf[i]
    print(shelf)
