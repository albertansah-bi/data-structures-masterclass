def count_walks(names):
    walks = 0
    for last in range(len(names) - 1, 0, -1):
        walks = walks + 1
        swapped = False
        for i in range(last):
            if names[i] > names[i + 1]:
                names[i], names[i + 1] = names[i + 1], names[i]
                swapped = True
        if not swapped:
            return walks
    return walks

in_order = ["Ada", "Ben", "Eva", "Ida", "Jon", "Kim", "Leo", "Mia",
            "Noa", "Pia", "Roy", "Sam", "Tom", "Uma", "Viv"]
monday = ["Viv"] + in_order[:14]
tuesday = in_order[1:] + ["Ada"]

print("Already in order:", count_walks(in_order))
print("Viv in front:", count_walks(monday))
print("Ada at the end:", count_walks(tuesday))
