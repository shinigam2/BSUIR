from enum import Enum
from typing import List, Optional
from datetime import datetime
from finance.payment import Payment
from orders.order_item import OrderItem
from orders.exceptions import OrderNotPaidError, InvalidOrderStatusError
from dining.table import Table
from dining.customer import Customer
from staff.base import Worker

## @brief Статусы жизненного цикла заказа в ресторане.
#  @details Определяет последовательные состояния заказа:
#  от создания официантом до завершения после оплаты и уборки.
class OrderStatus(Enum):
    CREATED = "создан"
    CONFIRMED = "подтверждён"
    PREPARING = "готовится"
    READY = "готов"
    SERVED = "подан"
    PAID = "оплачен"
    COMPLETED = "завершён"

## @brief Заказ в ресторане — центральный элемент бизнес-логики.
#  @details Связывает столик, клиента, официанта и список блюд (OrderItem).
#  Управляет жизненным циклом через строгую последовательность статусов.
#  Поддерживает расчёт итоговой стоимости, оплату через финансовые методы
#  и валидацию операций в зависимости от текущего состояния.
class Order:
    def __init__(
        self,
        table: Optional[Table] = None,
        customer: Optional[Customer] = None,
        waiter: Optional[Worker] = None
    ):
        self.id = id(self)  # временный ID (в реальном проекте — UUID или автоинкремент)
        self.table = table
        self.customer = customer
        self.waiter = waiter
        self.items: List[OrderItem] = []
        self.status = OrderStatus.CREATED
        self.created_at = datetime.now()
        self.paid_at: Optional[datetime] = None

    def add_item(self, item: OrderItem) -> None:
        if self.status not in (OrderStatus.CREATED, OrderStatus.CONFIRMED):
            raise InvalidOrderStatusError("Можно добавлять блюда только до подтверждения заказа")
        self.items.append(item)

    def confirm(self) -> None:
        """Подтверждение заказа (официант отправляет на кухню)."""
        if self.status != OrderStatus.CREATED:
            raise InvalidOrderStatusError("Заказ уже подтверждён")
        if not self.items:
            raise InvalidOrderStatusError("Нельзя подтвердить пустой заказ")
        self.status = OrderStatus.CONFIRMED

    def mark_as_paid(self) -> None:
        """Отметить заказ как оплаченный."""
        if self.status != OrderStatus.SERVED:
            raise InvalidOrderStatusError("Можно оплатить только поданный заказ")
        self.status = OrderStatus.PAID
        self.paid_at = datetime.now()

    def complete(self) -> None:
        """Окончательно завершить заказ (например, после уборки стола)."""
        if self.status != OrderStatus.PAID:
            raise OrderNotPaidError("Нельзя завершить неоплаченный заказ")
        self.status = OrderStatus.COMPLETED

    def get_total(self) -> float:
        return sum(item.get_total_price() for item in self.items)

    def __str__(self):
        table_info = f"Стол {self.table.id}" if self.table else "Без стола"
        total = self.get_total()
        return f"Заказ #{self.id} ({table_info}) на {total:.2f} руб. [{self.status.value}]"
    
    def pay_with(self, payment: 'Payment') -> None:
        """Оплатить заказ через указанный метод."""
        from orders.exceptions import InvalidOrderStatusError
        if self.status != OrderStatus.SERVED:
            raise InvalidOrderStatusError("Можно оплатить только поданный заказ")
        if payment.execute():
            self.mark_as_paid()
        else:
            raise ValueError("Платёж не прошёл")