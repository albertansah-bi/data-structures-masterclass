from shop import sales

total = 0
looks = 0
for sale in sales:
    looks = looks + 1
    if sale.day == 200:
        total = total + sale.cakes

print(total, "cakes")
print(looks, "looks")
