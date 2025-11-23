from orders.order import Order
from typing import List

## @brief Счёт (фактура) для заказа в ресторане.
#  @details Формирует текстовое представление счёта с информацией о клиенте,
#  столике, перечнем заказанных блюд и итоговой суммой.
#  Используется для печати или отображения финального счёта клиенту.
class Bill:
    def __init__(self, order: Order):
        self.order = order

    def generate(self) -> str:
        lines = [
            f"Счёт для {self.order.customer or 'Гостя'}",
            f"Стол: {self.order.table.id if self.order.table else '—'}",
            "=" * 40,
        ]
        for item in self.order.items:
            lines.append(str(item))
        lines.append("=" * 40)
        lines.append(f"ИТОГО: {self.order.get_total():.2f} руб.")
        return "\n".join(lines)

    def __str__(self):
        return self.generate()