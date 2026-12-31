from shop import sales

boxes = []
for day in range(366):
    boxes.append([])
for sale in sales:
    boxes[sale.day].append(sale)

looks = 0
for day in range(1, 366):
    total = 0
    for sale in boxes[day]:
        looks = looks + 1
        total = total + sale.cakes

print(looks, "looks with the boxes")
