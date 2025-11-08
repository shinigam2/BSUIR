import pytest
from restaurant import Restaurant
from dining.table import Table
from staff.roles import Waiter
from menu.menu import Menu
from menu.category import Category
from menu.dish import Dish


@pytest.fixture
def restaurant():
    rms = Restaurant("Test Restaurant")
    rms.open()
    return rms

@pytest.fixture
def sample_table():
    return Table(1, 4)

@pytest.fixture
def sample_waiter():
    return Waiter("Анна", "зал")

@pytest.fixture
def sample_menu():
    menu = Menu()
    category = Category("Горячее")
    dish = Dish("Паста", 500.0, 15)
    category.add_dish(dish)
    menu.add_category(category)
    return menu