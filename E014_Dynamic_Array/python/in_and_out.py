def zoe(part):
    places = 8
    count = 8
    moves = 0
    for visit in range(1000):
        if count == places:
            places = places * 2
            moves = moves + count
        count = count + 1
        count = count - 1
        if count == places // part:
            places = places // 2
            moves = moves + count
    return moves

print("smaller at a half:", zoe(2), "moves")
print("smaller at a quarter:", zoe(4), "moves")
