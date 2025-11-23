## @brief Валидатор паролей для онлайн-платежей.
#  @details Проверяет соответствие пароля требованиям безопасности:
#  длина не менее 8 символов, наличие хотя бы одной заглавной буквы и хотя бы одной цифры.
#  Используется при создании платёжной карты с онлайн-доступом.
class PasswordValidator:
    @staticmethod
    def validate(password: str) -> bool:
        """Пароль должен быть ≥8 символов, с цифрой и заглавной буквой."""
        if len(password) < 8:
            return False
        if not any(c.isupper() for c in password):
            return False
        if not any(c.isdigit() for c in password):
            return False
        return True