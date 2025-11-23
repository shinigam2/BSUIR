from datetime import datetime, timedelta
from dining.table import Table
from dining.customer import Customer
from exceptions import EntityNotFoundError


## @brief Бронирование столика в ресторане.
#  @details Связывает клиента, столик и время бронирования.
#  Используется для управления посадкой гостей и планирования загрузки зала.
class Reservation:
    def __init__(self, customer: Customer, table: Table, time: datetime):
        self.customer = customer
        self.table = table
        self.time = time
        self.is_completed = False

    def __str__(self):
        return f"Бронь: {self.customer} на {self.table} в {self.time.strftime('%H:%M')}"