class Cake:
    def __init__(self, flavour):
        self.flavour = flavour

a = Cake("lemon")
b = Cake("lemon")
b.flavour = "vanilla"
print(a.flavour)
