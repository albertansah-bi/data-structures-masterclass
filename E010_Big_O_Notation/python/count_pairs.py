for n in [10, 20, 40]:
    looks = 0
    for first in range(n):
        for second in range(first + 1, n):
            looks = looks + 1
    print(n, "tickets:", looks, "looks")
