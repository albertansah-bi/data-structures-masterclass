from bisect import bisect_left

shelf = ["Ada", "Ben", "Kim", "Leo"]
place = bisect_left(shelf, "Eva")
print("Eva belongs in place", place)
shelf.insert(place, "Eva")
print(shelf)
