cakes = int(input("How many cakes? "))
while cakes < 1 or cakes > 12:
    print("Please choose from 1 to 12.")
    cakes = int(input("How many cakes? "))
for n in range(1, cakes + 1):
    print(f"Baking cake {n}")
print("Done!")
