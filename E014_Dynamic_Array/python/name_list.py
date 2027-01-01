class NameList:
    def __init__(self):
        self.boxes = [None]
        self.count = 0

    def resize(self, places):
        new = [None] * places
        for index in range(self.count):
            new[index] = self.boxes[index]
        self.boxes = new

    def add(self, name):
        if self.count == len(self.boxes):
            self.resize(2 * len(self.boxes))
        self.boxes[self.count] = name
        self.count = self.count + 1

    def pop(self):
        if self.count == 0:
            raise IndexError("the list is empty")
        self.count = self.count - 1
        name = self.boxes[self.count]
        self.boxes[self.count] = None
        if self.count > 0 and self.count == len(self.boxes) // 4:
            self.resize(len(self.boxes) // 2)
        return name

    def __len__(self):
        return self.count

    def __getitem__(self, index):
        if index < 0 or index >= self.count:
            raise IndexError("there is no such place")
        return self.boxes[index]
