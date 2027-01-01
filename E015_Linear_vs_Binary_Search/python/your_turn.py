shelf = ["Ada", "Ben", "Eva", "Ida", "Jon", "Kim", "Leo", "Mia",
         "Noa", "Pia", "Roy", "Sam", "Tom", "Uma", "Viv"]

low = 0
high = len(shelf) - 1
while low <= high:
    middle = (low + high) // 2
    print("place", middle, shelf[middle])
    if shelf[middle] == "Jon":
        break
    if shelf[middle] < "Jon":
        low = middle + 1
    else:
        high = middle - 1
