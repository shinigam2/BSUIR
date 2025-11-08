"""
Конкретные роли работников.
"""

from staff.base import Worker


class Waiter(Worker):
    @property
    def role(self) -> str:
        return "Официант"

    def _prepare_for_work(self) -> None:
        msg = f"Официант {self._name} надел форму и проверил заказы в {self._area}"
        if self._level == "senior":
            msg += " и провёл инструктаж для новичков"
        print(msg + ".")

    def _finish_work(self) -> None:
        print(f"Официант {self._name} передал заказы и убрал зал.")


class Cook(Worker):
    @property
    def role(self) -> str:
        return "Повар"

    def _prepare_for_work(self) -> None:
        msg = f"Повар {self._name} разогрел плиту и проверил ингредиенты на кухне"
        if self._level == "senior":
            msg += " и проверил сроки годности"
        print(msg + ".")

    def _finish_work(self) -> None:
        print(f"Повар {self._name} выключил оборудование и убрал рабочее место.")


class Manager(Worker):
    @property
    def role(self) -> str:
        return "Менеджер"

    def _prepare_for_work(self) -> None:
        print(f"Менеджер {self._name} проверил кассу и план на день в офисе.")

    def _finish_work(self) -> None:
        print(f"Менеджер {self._name} составил отчёт и передал смену.")