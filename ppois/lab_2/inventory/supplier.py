class Supplier:
    def __init__(self, name: str, contact: str = ""):
        self.name = name
        self.contact = contact

    def __str__(self):
        return self.name