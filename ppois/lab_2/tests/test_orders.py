import pytest
from orders.bill import Bill
from orders.order import Order
from orders.order_item import OrderItem
from menu.dish import Dish
from dining.customer import Customer


class TestBill:
    def test_bill_generation(self):
        # Подготовка заказа
        dish = Dish("Салат", 300.0, 5)
        order = Order(customer=Customer("Мария"))
        order.add_item(OrderItem(dish, quantity=2))
        order.confirm()

        # Генерация счёта
        bill = Bill(order)
        output = str(bill)

        assert "Счёт для Мария" in output
        assert "2x Салат" in output
        assert "ИТОГО: 600.00 руб." in output