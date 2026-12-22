"""модуль: algokit.algorithms.base объявляет базовый интерфейс сортировки"""

from typing import Any, Callable, List, Optional

from ..parsers import InputValidator


class BaseSorter:
    """класс BaseSorter: задает базовый интерфейс сортировки без изменения входного списка"""

    name: str = "base"

    def __init__(self) -> None:
        """метод BaseSorter.__init__: создает валидатор для проверки списка и key"""
        self._validator = InputValidator()

    def sort(
        self,
        items: List[Any],
        key: Optional[Callable[[Any], Any]] = None,
    ) -> List[Any]:
        """метод BaseSorter.sort: требует переопределения в дочернем классе и выбрасывает NotImplementedError"""
        raise NotImplementedError(
            "ошибка[E004]: метод BaseSorter.sort не реализован; требуется переопределение в дочернем классе"
        )

    def _extract_key(
        self,
        item: Any,
        key: Optional[Callable[[Any], Any]],
    ) -> Any:
        """метод _extract_key: возвращает сравниваемое значение ключа для элемента"""
        if key is None:
            return item
        return key(item)
