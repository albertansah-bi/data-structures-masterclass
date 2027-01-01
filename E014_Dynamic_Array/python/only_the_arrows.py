import sys

from name_list import NameList

text = "candy" * 1_000_000
row = NameList()
row.add(text)
before = id(row[0])

for number in range(1000):
    row.add(number)

print("still at the same address:", id(row[0]) == before)
print("the text:", len(text), "letters")
print("one arrow:", sys.getsizeof([text]) - sys.getsizeof([]), "bytes")
