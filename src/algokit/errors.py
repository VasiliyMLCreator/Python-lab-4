"""ошибка: модуль algokit.errors объявляет иерархию исключений пакета"""


class AlgoKitError(Exception):
    """ошибка[E000]: представляет базовое исключение пакета algokit"""


class EmptyStructureError(AlgoKitError):
    """ошибка[E001]: сигнализирует о пустом контейнере и прерывает извлечение или просмотр"""


class InvalidInputError(AlgoKitError):
    """ошибка[E002]: сигнализирует о недопустимом значении аргумента при проверке ограничений"""


class InvalidTypeError(AlgoKitError, TypeError):
    """ошибка[E003]: сигнализирует о неожиданном типе аргумента при проверке типа"""
