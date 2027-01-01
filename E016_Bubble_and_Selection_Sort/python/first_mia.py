names = ["Leo"] * 330 + ["Mia"] * 390 + ["Noa"] * 280

low = 0
high = len(names) - 1
found = None
looks = 0
while low <= high:
    looks = looks + 1
    middle = (low + high) // 2
    if names[middle] == "Mia":
        found = middle
        high = middle - 1
    elif names[middle] < "Mia":
        low = middle + 1
    else:
        high = middle - 1

print("first Mia: place", found)
print("looks:", looks)
