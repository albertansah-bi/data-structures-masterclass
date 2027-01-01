names = 0
looks = 0
while names < 1_000_000:
    names = names + 1 + names
    looks = looks + 1
    print(looks, "looks:", names, "names")
