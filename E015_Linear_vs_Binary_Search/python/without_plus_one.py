# This program never ends. Press Ctrl + C to stop it.
def broken_search(names, target):
    low = 0
    high = len(names) - 1
    while low <= high:
        middle = (low + high) // 2
        print("low", low, "high", high, "middle", middle)
        if names[middle] == target:
            return middle
        if names[middle] < target:
            low = middle
        else:
            high = middle

shelf = ["Ada", "Ben", "Eva", "Ida", "Jon", "Kim", "Leo", "Mia",
         "Noa", "Pia", "Roy", "Sam", "Tom", "Uma", "Viv"]

print(broken_search(shelf, "Viv"))
