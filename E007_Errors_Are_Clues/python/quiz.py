def big_orders(orders):
    big = 0
    for cakes in orders:
        if cakes > 10:
            big = big + 1
        return big

print(big_orders([3, 12, 15]))
