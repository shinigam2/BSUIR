class Address:
    def __init__(self, street: str, building: str, apartment: str = "", city: str = "Москва"):
        self.street = street
        self.building = building
        self.apartment = apartment
        self.city = city

    def __str__(self):
        apt = f", кв. {self.apartment}" if self.apartment else ""
        return f"{self.city}, ул. {self.street}, д. {self.building}{apt}"