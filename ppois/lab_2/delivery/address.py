## @brief Адрес доставки или местоположения клиента.
#  @details Содержит улицу, номер дома, квартиру и город.
#  Используется в модуле доставки для указания места доставки заказа.
class Address:
    def __init__(self, street: str, building: str, apartment: str = "", city: str = "Минск"):
        self.street = street
        self.building = building
        self.apartment = apartment
        self.city = city

    def __str__(self):
        apt = f", кв. {self.apartment}" if self.apartment else ""
        return f"{self.city}, ул. {self.street}, д. {self.building}{apt}"