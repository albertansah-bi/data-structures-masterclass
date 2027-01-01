def one_by_one(names, target):
    looks = 0
    for index in range(len(names)):
        looks = looks + 1
        if names[index] == target:
            return index, looks
    return None, looks

shelf = ["Ada", "Ben", "Eva", "Ida", "Jon", "Kim", "Leo", "Mia",
         "Noa", "Pia", "Roy", "Sam", "Tom", "Uma", "Viv"]

print(one_by_one(shelf, "Ada"))
print(one_by_one(shelf, "Viv"))
print(one_by_one(shelf, "Zoe"))
