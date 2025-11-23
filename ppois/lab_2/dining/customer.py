## @brief Клиент (гость) ресторана.
#  @details Представляет посетителя, делающего заказ или бронирование.
#  Содержит имя и контактный телефон (опционально).
class Customer:
    def __init__(self, name: str, phone: str = ""):
        self.name = name
        self.phone = phone

    def __str__(self):
        return self.name