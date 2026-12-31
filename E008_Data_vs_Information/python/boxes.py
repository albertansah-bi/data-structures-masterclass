from shop import sales

boxes = []
for day in range(366):
    boxes.append([])
for sale in sales:
    boxes[sale.day].append(sale)

total = 0
looks = 0
for sale in boxes[200]:
    looks = looks + 1
    total = total + sale.cakes

print(total, "cakes")
print(looks, "looks")
