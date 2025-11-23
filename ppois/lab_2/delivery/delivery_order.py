from enum import Enum
from datetime import datetime
from typing import Optional
from orders.order import Order
from delivery.address import Address
from delivery.courier import Courier


## @brief Статусы доставки заказа.
#  @details Перечисление возможных состояний заказа на доставку:
#  от создания до завершения или отмены.
class DeliveryStatus(Enum):
    CREATED = "создан"
    ASSIGNED = "назначен курьер"
    PICKED_UP = "забран из ресторана"
    DELIVERING = "в пути"
    DELIVERED = "доставлен"
    CANCELLED = "отменён"


## @brief Заказ на доставку еды клиенту.
#  @details Связывает основной заказ, адрес доставки и курьера.
#  Управляет жизненным циклом доставки через статусы из DeliveryStatus.
#  Поддерживает отметку времени создания и завершения.
class DeliveryOrder:
    def __init__(self, order: 'Order', address: 'Address'):
        self.id = id(self)
        self.order = order
        self.address = address
        self.courier: Optional['Courier'] = None
        self.status = DeliveryStatus.CREATED
        self.created_at = datetime.now()
        self.delivered_at: Optional[datetime] = None

    def assign_courier(self, courier: Courier) -> None:
        if self.status != DeliveryStatus.CREATED:
            raise ValueError("Нельзя назначить курьера на уже обработанный заказ")
        self.courier = courier
        self.status = DeliveryStatus.ASSIGNED
        courier.assign_delivery(self)

    def mark_picked_up(self) -> None:
        if self.status != DeliveryStatus.ASSIGNED:
            raise ValueError("Заказ должен быть назначен курьеру")
        self.status = DeliveryStatus.PICKED_UP

    def mark_delivered(self) -> None:
        if self.status != DeliveryStatus.PICKED_UP:
            raise ValueError("Заказ должен быть забран из ресторана")
        self.status = DeliveryStatus.DELIVERED
        self.delivered_at = datetime.now()

    def __str__(self):
        return f"Доставка #{self.id} для {self.address} [{self.status.value}]"