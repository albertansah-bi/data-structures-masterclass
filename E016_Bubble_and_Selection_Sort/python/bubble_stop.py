def bubble_sort(names):
    for last in range(len(names) - 1, 0, -1):
        swapped = False
        for i in range(last):
            if names[i] > names[i + 1]:
                names[i], names[i + 1] = names[i + 1], names[i]
                swapped = True
        if not swapped:
            return
