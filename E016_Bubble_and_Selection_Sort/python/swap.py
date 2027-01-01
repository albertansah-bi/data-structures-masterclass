left = "Sam"
right = "Ben"
left = right
right = left
print(left, right)

left = "Sam"
right = "Ben"
left, right = right, left
print(left, right)
