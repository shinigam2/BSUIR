import pytest
from restaurant import Restaurant
from exceptions import (
    InvalidOperationError,
    SystemNotReadyError,
    EntityNotFoundError
)
from dining.table import Table
from staff.roles import Waiter
from menu.menu import Menu
from menu.category import Category
from menu.dish import Dish
from orders.order import Order


class TestRestaurant:
    def test_create_restaurant(self):
        rms = Restaurant("Test")
        assert rms.name == "Test"
        assert not rms.is_open()

    def test_open_close(self):
        rms = Restaurant("Test")
        rms.open()
        assert rms.is_open()
        rms.close()
        assert not rms.is_open()

    def test_open_twice_raises_error(self):
        rms = Restaurant("Test")
        rms.open()
        with pytest.raises(InvalidOperationError, match="уже открыт"):
            rms.open()

    def test_close_twice_raises_error(self):
        rms = Restaurant("Test")
        rms.open()
        rms.close()
        with pytest.raises(InvalidOperationError, match="уже закрыт"):
            rms.close()

    def test_ensure_open_raises_when_closed(self):
        rms = Restaurant("Test")
        with pytest.raises(SystemNotReadyError, match="закрыт"):
            rms.ensure_open()

    # === Тесты для персонала ===
    def test_hire_worker(self):
        rms = Restaurant("Test")
        rms.open()
        waiter = Waiter("Анна", "зал")
        rms.hire_worker(waiter)
        assert len(rms._workers) == 1

    def test_hire_worker_when_closed_raises_error(self):
        rms = Restaurant("Test")
        waiter = Waiter("Анна", "зал")
        with pytest.raises(SystemNotReadyError, match="закрыт"):
            rms.hire_worker(waiter)

    def test_add_table(self):
        rms = Restaurant("Test")
        table = Table(1, 4)
        rms.add_table(table)
        assert len(rms._tables) == 1

    def test_get_free_table(self):
        rms = Restaurant("Test")
        table1 = Table(1, 2)
        table2 = Table(2, 4)
        rms.add_table(table1)
        rms.add_table(table2)
        free = rms.get_free_table(min_capacity=2)
        assert free.id == 1

    def test_get_free_table_no_capacity_raises_error(self):
        rms = Restaurant("Test")
        table = Table(1, 2)
        rms.add_table(table)
        with pytest.raises(EntityNotFoundError, match="Нет свободных столов"):
            rms.get_free_table(min_capacity=4)

    def test_set_menu(self):
        rms = Restaurant("Test")
        menu = Menu()
        rms.set_menu(menu)
        assert rms._menu == menu

    def test_find_dish_in_menu(self):
        rms = Restaurant("Test")
        dish = Dish("Паста", 500.0, 15)
        category = Category("Горячее")
        category.add_dish(dish)
        menu = Menu()
        menu.add_category(category)
        rms.set_menu(menu)
        found = rms.find_dish_in_menu("Паста")
        assert found.name == "Паста"

    def test_find_nonexistent_dish_raises_error(self):
        rms = Restaurant("Test")
        menu = Menu()
        rms.set_menu(menu)
        with pytest.raises(EntityNotFoundError, match="не найдено в меню"):
            rms.find_dish_in_menu("Суп из дождевых червей")

    def test_create_order(self):
        rms = Restaurant("Test")
        rms.open()
        order = rms.create_order()
        assert isinstance(order, Order)
        assert len(rms._orders) == 1