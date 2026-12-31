class Note:
    def __init__(self, hour, kind, cakes):
        self.hour = hour
        self.kind = kind
        self.cakes = cakes

notes = [
    Note(10, "chocolate", 6), Note(9, "lemon", 2),
    Note(16, "lemon", 3), Note(10, "lemon", 7),
    Note(14, "chocolate", 1), Note(10, "chocolate", 5),
    Note(9, "chocolate", 1), Note(14, "lemon", 4),
]

# When are we busy?
for hour in [9, 10, 14, 16]:
    total = 0
    for note in notes:
        if note.hour == hour:
            total = total + note.cakes
    print(hour, total)

# Which cake do people like more?
for kind in ["chocolate", "lemon"]:
    total = 0
    for note in notes:
        if note.kind == kind:
            total = total + note.cakes
    print(kind, total)
