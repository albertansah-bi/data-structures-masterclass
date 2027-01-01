from search import binary_search

shelf = ["Ada", "Eva", "Ida", "Jon", "Kim", "Leo", "Mia", "Noa",
         "Pia", "Roy", "Sam", "Tom", "Uma", "Viv", "Ben"]

print("Ben:", binary_search(shelf, "Ben"))
shelf.sort()
print("Ben:", binary_search(shelf, "Ben"))
