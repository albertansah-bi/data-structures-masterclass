def selection_sort(names):
    for place in range(len(names) - 1):
        smallest = place
        for i in range(place + 1, len(names)):
            if names[i] < names[smallest]:
                smallest = i
        names[place], names[smallest] = names[smallest], names[place]

if __name__ == "__main__":
    shelf = ["Sam", "Ben", "Uma", "Ada", "Leo"]
    selection_sort(shelf)
    print(shelf)
