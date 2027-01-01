import sys

guests = []
before = sys.getsizeof(guests)
for number in range(1, 41):
    guests.append("Ada")
    now = sys.getsizeof(guests)
    if now != before:
        print("name", number, "-", now, "bytes")
        before = now
