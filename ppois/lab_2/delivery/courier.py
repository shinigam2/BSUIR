from staff.base import Worker


class Courier(Worker):
    """Курьер — особый тип работника."""

    @property
    def role(self) -> str:
        return "Курьер"

    def _prepare_for_work(self) -> None:
        msg = f"Курьер {self._name} проверил сумку и зарядил телефон"
        if self._level == "senior":
            msg += " и забронировал парковку у ТЦ"
        print(msg + ".")

    def _finish_work(self) -> None:
        print(f"Курьер {self._name} сдал отчёты и зарядил самокат.")

    def assign_delivery(self, delivery_order) -> None:
        from delivery.delivery_order import DeliveryOrder  # ← локальный импорт
        if not isinstance(delivery_order, DeliveryOrder):
            raise ValueError("Ожидался объект DeliveryOrder")
        print(f"Курьер {self._name} получил заказ #{delivery_order.id} на доставку.")