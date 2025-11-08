"""
Счёт для заказа.
"""

from orders.order import Order
from typing import List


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