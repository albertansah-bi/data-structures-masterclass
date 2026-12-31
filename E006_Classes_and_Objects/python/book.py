class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def is_long(self):
        return self.pages > 300

short_one = Book("Cakes for Robots", 40)
long_one = Book("Cakes for Everyone", 500)
print(short_one.is_long())
print(long_one.is_long())
