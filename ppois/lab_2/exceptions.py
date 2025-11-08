class RestaurantError(Exception):
    """Базовое исключение"""
    pass

class InvalidOperationError(RestaurantError):
    """Вызывается при попытке выполнить недопустимую операцию."""
    pass

class EntityNotFoundError(RestaurantError):
    """Вызывается, когда запрашиваемый объект (стол, работник, блюдо и т.д.) не найден."""
    pass


class PermissionDeniedError(RestaurantError):
    """Вызывается, когда у пользователя/работника нет прав на выполнение действия."""
    pass


class SystemNotReadyError(RestaurantError):
    """Вызывается, если система не готова к операции (например, ресторан закрыт)."""
    pass