"""
Валидация паролей для онлайн-платежей.
"""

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