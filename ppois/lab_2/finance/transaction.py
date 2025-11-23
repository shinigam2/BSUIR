from datetime import datetime
from enum import Enum
from typing import Optional


## @brief Типы финансовых транзакций.
#  @details Перечисление поддерживаемых операций: перевод, пополнение, снятие и оплата заказа.
class TransactionType(Enum):
    TRANSFER = "перевод"
    DEPOSIT = "пополнение"
    WITHDRAWAL = "снятие"
    PAYMENT = "оплата заказа"


## @brief Финансовая транзакция — неизменяемая запись о движении средств.
#  @details Содержит сумму, тип операции, счёт-источник, счёт-получатель, 
#  идентификатор заказа (если применимо), описание и временную метку.
#  Используется для аудита и журналирования всех финансовых операций в системе.
class Transaction:
    def __init__(
        self,
        amount: float,
        transaction_type: TransactionType,
        from_account: Optional[str] = None,
        to_account: Optional[str] = None,
        order_id: Optional[int] = None,
        description: str = ""
    ):
        if amount <= 0:
            raise ValueError("Сумма транзакции должна быть положительной")
        
        self.id = id(self)
        self.amount = amount
        self.type = transaction_type
        self.from_account = from_account
        self.to_account = to_account
        self.order_id = order_id
        self.description = description or f"{transaction_type.value} {amount:.2f} руб."
        self.timestamp = datetime.now()

    def __str__(self):
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M')}] {self.description}"

    def __repr__(self):
        return f"<Transaction(id={self.id}, type={self.type.name}, amount={self.amount})>"