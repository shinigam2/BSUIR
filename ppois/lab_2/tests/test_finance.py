import pytest
from finance.bank_account import BankAccount
from finance.exceptions import InsufficientFundsError
from finance.card import Card, CardExpiredError, InvalidCVVError, InvalidCardNumberError
from datetime import datetime
from finance.payment import CardPayment, CashPayment
from finance.exceptions import InvalidCVVError
from finance.password_validator import PasswordValidator


class TestBankAccount:
    def test_deposit(self):
        account = BankAccount("123", 100.0)
        account.deposit(50.0)
        assert account.balance == 150.0

    def test_withdraw(self):
        account = BankAccount("123", 100.0)
        account.withdraw(30.0)
        assert account.balance == 70.0

    def test_withdraw_insufficient_funds(self):
        account = BankAccount("123", 50.0)
        with pytest.raises(InsufficientFundsError):
            account.withdraw(100.0)

    def test_transfer(self):
        acc1 = BankAccount("1", 100.0)
        acc2 = BankAccount("2", 0.0)
        acc1.transfer_to(acc2, 40.0)
        assert acc1.balance == 60.0
        assert acc2.balance == 40.0

class TestPasswordValidator:
    def test_valid_password(self):
        assert PasswordValidator.validate("SecurePass123") is True

    def test_too_short(self):
        assert PasswordValidator.validate("Pass1") is False

    def test_no_uppercase(self):
        assert PasswordValidator.validate("securepass123") is False

    def test_no_digit(self):
        assert PasswordValidator.validate("SecurePass") is False

class TestCard:
    def test_valid_card(self):
        account = BankAccount("123", 1000.0)
        card = Card(
            card_number="4242424242424242",
            cvv="123",
            expiry_month=12,
            expiry_year=2027,
            owner="Test",
            bank_account=account
        )
        assert card.card_number == "4242424242424242"

    def test_invalid_card_number(self):
        account = BankAccount("123", 1000.0)
        with pytest.raises(InvalidCardNumberError):
            Card("123", "123", 12, 2027, "Test", account)

    def test_invalid_cvv(self):
        account = BankAccount("123", 1000.0)
        with pytest.raises(InvalidCVVError):
            Card("4242424242424242", "12", 12, 2027, "Test", account)

    def test_expired_card(self):
        account = BankAccount("123", 1000.0)
        last_year = datetime.now().year - 1
        with pytest.raises(CardExpiredError):
            Card("4242424242424242", "123", 12, last_year, "Test", account)

    def test_verify_cvv(self):
        account = BankAccount("123", 1000.0)
        card = Card("4242424242424242", "123", 12, 2027, "Test", account)
        assert card.verify_cvv("123") is True
        assert card.verify_cvv("456") is False

class TestPayment:
    def test_cash_payment_success(self):
        # Создаём блюдо и заказ внутри теста
        from menu.dish import Dish
        from orders.order import Order, OrderStatus
        from orders.order_item import OrderItem
        from finance.payment import CashPayment

        dish = Dish("Пицца", 600.0, 20)
        order = Order()
        order.add_item(OrderItem(dish, quantity=1))
        order.confirm()
        order.status = OrderStatus.SERVED 
        order.mark_as_paid()

        payment = CashPayment(order, amount=1000.0)
        assert payment.execute() is True
        assert payment.is_successful is True

    def test_cash_payment_insufficient(self):
        from menu.dish import Dish
        from orders.order import Order, OrderStatus
        from orders.order_item import OrderItem
        from finance.payment import CashPayment

        dish = Dish("Салат", 300.0, 5)
        order = Order()
        order.add_item(OrderItem(dish, quantity=1))
        order.confirm()
        order.status = OrderStatus.SERVED
        order.mark_as_paid()

        payment = CashPayment(order, amount=100.0) 
        with pytest.raises(ValueError, match="меньше итога"):
            payment.execute()

    def test_card_payment_success(self):
        from menu.dish import Dish
        from orders.order import Order, OrderStatus
        from orders.order_item import OrderItem
        from finance.bank_account import BankAccount
        from finance.card import Card
        from finance.payment import CardPayment

        # Заказ
        dish = Dish("Паста", 520.0, 15)
        order = Order()
        order.add_item(OrderItem(dish, quantity=1))
        order.confirm()
        order.status = OrderStatus.SERVED
        order.mark_as_paid()

        # Карта и счёт
        account = BankAccount("123", 2000.0)
        card = Card(
            card_number="4242424242424242",
            cvv="123",
            expiry_month=12,
            expiry_year=2027,
            owner="Test",
            bank_account=account,
            online_password="SecurePass123"
        )

        payment = CardPayment(
            order=order,
            amount=order.get_total(),
            card=card,
            cvv="123",
            password="SecurePass123"
        )
        assert payment.execute() is True
        assert account.balance == 2000.0 - order.get_total()

    def test_card_payment_invalid_cvv(self):
        from menu.dish import Dish
        from orders.order import Order, OrderStatus
        from orders.order_item import OrderItem
        from finance.bank_account import BankAccount
        from finance.card import Card
        from finance.payment import CardPayment
        from finance.exceptions import InvalidCVVError

        dish = Dish("Десерт", 250.0, 10)
        order = Order()
        order.add_item(OrderItem(dish, quantity=1))
        order.confirm()
        order.status = OrderStatus.SERVED
        order.mark_as_paid()

        account = BankAccount("123", 2000.0)
        card = Card("4242424242424242", "123", 12, 2027, "Test", account)

        payment = CardPayment(order, amount=300.0, card=card, cvv="999")
        with pytest.raises(InvalidCVVError):
            payment.execute()