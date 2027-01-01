class NameRow:
    def __init__(self, places):
        self.boxes = [None] * places
        self.count = 0

    def add(self, name):
        if self.count == len(self.boxes):
            raise IndexError("the row is full")
        self.boxes[self.count] = name
        self.count = self.count + 1

    def insert(self, index, name):
        if self.count == len(self.boxes):
            raise IndexError("the row is full")
        if index < 0 or index > self.count:
            raise IndexError("there is no such place")
        for place in range(self.count, index, -1):
            self.boxes[place] = self.boxes[place - 1]
        self.boxes[index] = name
        self.count = self.count + 1

    def delete(self, index):
        if index < 0 or index >= self.count:
            raise IndexError("there is no such place")
        for place in range(index, self.count - 1):
            self.boxes[place] = self.boxes[place + 1]
        self.count = self.count - 1
        self.boxes[self.count] = None

    def find(self, name):
        for index in range(self.count):
            if self.boxes[index] == name:
                return index
        return None
