from shop import sales

looks = 0
for day in range(1, 366):
    total = 0
    for sale in sales:
        looks = looks + 1
        if sale.day == day:
            total = total + sale.cakes

print(looks, "looks with the pile")
