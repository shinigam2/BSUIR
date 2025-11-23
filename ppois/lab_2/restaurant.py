from typing import List, Optional
from datetime import datetime
from logger import Logger
from exceptions import SystemNotReadyError, InvalidOperationError, EntityNotFoundError
from orders.order import Order
from orders.order import OrderStatus

## @brief Основной класс ресторана — центральный компонент всей RMS.
#  @details Управляет жизненным циклом ресторана (открытие/закрытие),
#  координирует персонал, столики, бронирования, меню, заказы и инвентарь.
#  Обеспечивает валидацию операций (например, запрет на работу в закрытом ресторане)
#  и централизованное логирование всех значимых событий.
class Restaurant:
    def __init__(self, name: str):
        if not name.strip():
            raise ValueError("Название ресторана не может быть пустым")
        self.name = name
        self._is_open = False
        self._logger = Logger()
        self._workers: List = []
        self._tables: List = []
        self._reservations: List = []
        self._menu = None
        self._orders: List = []
        self._inventory = None

        self._logger.log(f"Создан ресторан: {self.name}")

    def open(self) -> None:
        """Открыть ресторан для работы."""
        if self._is_open:
            raise InvalidOperationError(f"Ресторан '{self.name}' уже открыт")
        self._is_open = True
        self._logger.log(f"Ресторан '{self.name}' открыт для гостей")

    def close(self) -> None:
        """Закрыть ресторан."""
        if not self._is_open:
            raise InvalidOperationError(f"Ресторан '{self.name}' уже закрыт")
        self._is_open = False
        self._logger.log(f"Ресторан '{self.name}' закрыт")

    def is_open(self) -> bool:
        """Проверить, открыт ли ресторан."""
        return self._is_open

    def ensure_open(self) -> None:
        """Проверить, открыт ли ресторан, иначе вызвать исключение."""
        if not self._is_open:
            raise SystemNotReadyError(f"Ресторан '{self.name}' закрыт. Операция невозможна.")

    # === Методы для работы с персоналом ===
    def hire_worker(self, worker) -> None:
        """Нанять работника (должен быть экземпляром Worker)."""
        from staff.base import Worker
        if not isinstance(worker, Worker):
            raise InvalidOperationError("Можно нанимать только объекты типа Worker")
        self.ensure_open()
        worker.assign_to_restaurant(self)
        self._workers.append(worker)
        self._logger.log(f"Нанят {worker.role} {worker._name}")

    # === Методы для работы со столиками ===
    def add_table(self, table) -> None:
        """Добавить столик в ресторан."""
        from dining.table import Table
        if not isinstance(table, Table):
            raise InvalidOperationError("Можно добавлять только объекты типа Table")
        self._tables.append(table)
        self._logger.log(f"Добавлен {table}")

    def get_free_table(self, min_capacity: int = 1):
        """Найти свободный стол на указанное количество человек."""
        for table in self._tables:
            if not table.is_occupied() and table.capacity >= min_capacity:
                return table
        raise EntityNotFoundError(f"Нет свободных столов на {min_capacity}+ человек")

    # === Методы для бронирования ===
    def make_reservation(self, customer, time: datetime, table_id: int) -> None:
        """Создать бронирование."""
        from dining.customer import Customer
        from dining.table import Table
        from dining.reservation import Reservation

        if not isinstance(customer, Customer):
            raise InvalidOperationError("Клиент должен быть объектом Customer")

        # Находим стол
        table = None
        for t in self._tables:
            if t.id == table_id:
                table = t
                break
        if table is None:
            raise EntityNotFoundError(f"Стол с ID {table_id} не найден")

        if table.is_occupied():
            raise InvalidOperationError(f"Стол {table_id} уже занят")

        reservation = Reservation(customer, table, time)
        self._reservations.append(reservation)
        self._logger.log(f"Создана бронь: {reservation}")

    # === Вспомогательные методы ===
    def get_logger(self) -> Logger:
        """Возвращает логгер для использования другими компонентами."""
        return self._logger
    
    def set_menu(self, menu) -> None:
        """Установить меню ресторана."""
        from menu.menu import Menu
        if not isinstance(menu, Menu):
            raise InvalidOperationError("Меню должно быть объектом типа Menu")
        self._menu = menu
        self._logger.log(f"Меню установлено: {menu.name}")

    def find_dish_in_menu(self, dish_name: str):
        """Найти блюдо в текущем меню."""
        if self._menu is None:
            raise SystemNotReadyError("Меню не загружено")
        return self._menu.find_dish(dish_name)

    def create_order(self, table=None, customer=None, waiter=None) -> 'Order':
        """Создать новый заказ."""
        from orders.order import Order
        order = Order(table=table, customer=customer, waiter=waiter)
        self._orders.append(order)
        self._logger.log(f"Создан {order}")
        return order

    def get_active_orders(self):
        """Вернуть текущие заказы (не завершённые)."""
        from orders.order import OrderStatus
        return [o for o in self._orders if o.status != OrderStatus.COMPLETED]

    def set_inventory(self, inventory) -> None:
        from inventory.inventory import Inventory
        if not isinstance(inventory, Inventory):
            raise InvalidOperationError("Инвентарь должен быть объектом Inventory")
        self._inventory = inventory
        self._logger.log("Инвентарь ресторана настроен")