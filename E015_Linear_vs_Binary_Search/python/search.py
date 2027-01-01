def binary_search(names, target):
    low = 0
    high = len(names) - 1
    while low <= high:
        middle = (low + high) // 2
        if names[middle] == target:
            return middle
        if names[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return None
