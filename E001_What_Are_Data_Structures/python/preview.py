from contacts import (make_contacts, jumble,
                      one_by_one, by_halving)

ordered = make_contacts()
jumbled = jumble(ordered)
target = "Grace Hughes-Khan"

print("One by one:", one_by_one(jumbled, target))
print("By halving:", by_halving(ordered, target))
