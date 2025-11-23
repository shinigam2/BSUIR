from abc import ABC, abstractmethod
from finance.card import Card
from finance.exceptions import InsufficientFundsError, InvalidCVVError, InvalidPasswordError
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from orders.order import Order


## @brief Абстрактный базовый класс для всех видов платежей.
#  @details Определяет общий интерфейс для выполнения оплаты заказа.
#  Содержит проверку суммы и флаг успешности операции.
#  Реализации должны переопределить метод execute().
class Payment(ABC):
    def __init__(self, order: 'Order', amount: float):
        if amount <= 0:
            raise ValueError("Сумма платежа должна быть положительной")
        self.order = order
        self.amount = amount
        self.is_successful = False

    @abstractmethod
    def execute(self) -> bool:
        pass


## @brief Наличный платёж за заказ.
#  @details Простой способ оплаты наличными средствами.
#  Проверяет, что переданная сумма покрывает полную стоимость заказа.
class CashPayment(Payment):
    def execute(self) -> bool:
        if self.amount < self.order.get_total():
            raise ValueError("Сумма наличных меньше итога заказа")
        self.is_successful = True
        return True


## @brief Платёж с использованием банковской карты.
#  @details Выполняет верификацию CVV, пароля и баланса перед списанием средств.
#  Интегрируется с системой банковских счетов и логированием транзакций.
#  Поддерживает онлайн-платежи с дополнительной защитой паролем.
class CardPayment(Payment):
    def __init__(self, order: 'Order', amount: float, card: Card, cvv: str, password: str = None):
        super().__init__(order, amount)
        self.card = card
        self.cvv = cvv
        self.password = password

    def execute(self) -> bool:
        if not self.card.verify_cvv(self.cvv):
            raise InvalidCVVError("Неверный CVV")
        if not self.card.verify_password(self.password or ""):
            raise InvalidPasswordError("Неверный пароль")

        if self.card.bank_account.balance < self.amount:
            raise InsufficientFundsError("Недостаточно средств на карте")

        # Списываем деньги
        self.card.bank_account.withdraw(
            amount=self.amount,
            description=f"Оплата заказа #{self.order.id}",
            order_id=self.order.id
        )
        self.is_successful = True
        return True