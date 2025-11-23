import datetime
from finance.bank_account import BankAccount
from finance.exceptions import InvalidCardNumberError, InvalidCVVError, CardExpiredError, InvalidPasswordError
from finance.password_validator import PasswordValidator

## @brief Платёжная карта, привязанная к банковскому счёту.
#  @details Хранит номер карты, CVV, срок действия и опциональный пароль для онлайн-платежей.
#  Выполняет валидацию данных при создании и предоставляет методы для верификации.
#  Интегрируется с банковским счётом для проведения финансовых операций.
class Card:
    def __init__(
        self,
        card_number: str,
        cvv: str,
        expiry_month: int,
        expiry_year: int,
        owner: str,
        bank_account: BankAccount,
        online_password: str = None
    ):
        self.card_number = self._validate_card_number(card_number)
        self._cvv = self._validate_cvv(cvv)
        self._validate_expiry(expiry_month, expiry_year)
        self.owner = owner
        self.bank_account = bank_account
        self._online_password = None

        if online_password:
            if not PasswordValidator.validate(online_password):
                raise InvalidPasswordError("Пароль не соответствует требованиям безопасности")
            self._online_password = online_password

    @staticmethod
    def _validate_card_number(card_num: str) -> str:
        cleaned = card_num.replace(" ", "").replace("-", "")
        if not cleaned.isdigit() or len(cleaned) != 16:
            raise InvalidCardNumberError("Номер карты должен содержать 16 цифр")
        return cleaned

    @staticmethod
    def _validate_cvv(cvv: str) -> str:
        if not cvv.isdigit() or len(cvv) not in (3, 4):
            raise InvalidCVVError("CVV должен быть 3 или 4 цифры")
        return cvv

    @staticmethod
    def _validate_expiry(month: int, year: int):
        if not (1 <= month <= 12):
            raise ValueError("Месяц должен быть от 1 до 12")
        now = datetime.datetime.now()
        expiry = datetime.datetime(year, month, 1)
        if expiry < now:
            raise CardExpiredError("Карта просрочена")

    def verify_cvv(self, cvv: str) -> bool:
        return self._cvv == cvv

    def verify_password(self, password: str) -> bool:
        if self._online_password is None:
            return True  # пароль не требуется
        return self._online_password == password