from finance.exceptions import InsufficientFundsError
from finance.transaction import Transaction, TransactionType
from logger import Logger
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from finance.transaction import Transaction

## @brief Банковский счёт с поддержкой финансовых операций и журналирования транзакций.
#  @details Управляет балансом, позволяет вносить средства, снимать деньги и выполнять переводы.
#  Ведёт полную историю транзакций (пополнение, снятие, перевод) и интегрируется с системой логирования.
#  Поддерживает проверку активности счёта и контроль за остатком средств.
class BankAccount:
    def __init__(self, account_number: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Баланс не может быть отрицательным")
        self.account_number = account_number
        self._balance = balance
        self._is_active = True
        self._transactions: list['Transaction'] = []

    def deposit(self, amount: float, description: str = "", order_id: int = None):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self._balance += amount
        tx = Transaction(
            amount=amount,
            transaction_type=TransactionType.DEPOSIT,
            to_account=self.account_number,
            order_id=order_id,
            description=description
        )
        self._transactions.append(tx)
        Logger().log(str(tx))

    def withdraw(self, amount: float, description: str = "", order_id: int = None):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        if self._balance < amount:
            raise InsufficientFundsError(f"Недостаточно средств на счёте {self.account_number}")
        self._balance -= amount
        tx = Transaction(
            amount=amount,
            transaction_type=TransactionType.WITHDRAWAL,
            from_account=self.account_number,
            order_id=order_id,
            description=description
        )
        self._transactions.append(tx)
        Logger().log(str(tx))

    def transfer_to(self, other: 'BankAccount', amount: float, description: str = ""):
        if not self._is_active or not other._is_active:
            raise ValueError("Счёт не активен")
        self.withdraw(amount, description=f"Перевод на {other.account_number}", order_id=None)
        other.deposit(amount, description=f"Перевод от {self.account_number}", order_id=None)
        tx = Transaction(
            amount=amount,
            transaction_type=TransactionType.TRANSFER,
            from_account=self.account_number,
            to_account=other.account_number,
            description=description or f"Перевод между счетами"
        )
        Logger().log(str(tx))


    def get_transaction_history(self) -> list:
        """Возвращает копию списка всех транзакций по счёту."""
        return self._transactions.copy()

    @property
    def balance(self) -> float:
        return self._balance