"""модуль: algokit.algorithms.quickselect объявляет алгоритм поиска k-го элемента"""

from typing import Any, Callable, List, Optional

from ..errors import InvalidInputError
from ..parsers import InputValidator


class QuickSelector:
    """класс QuickSelector: ищет k-й по величине элемент по схеме разделения Ломуто"""

    def __init__(self) -> None:
        """метод QuickSelector.__init__: создает валидатор для проверки аргументов"""
        self._validator = InputValidator()

    def select(
        self,
        items: List[Any],
        index: int,
        key: Optional[Callable[[Any], Any]] = None,
    ) -> Any:
        """метод QuickSelector.select: находит элемент на позиции index за O(n) в среднем без изменения входа"""
        copied_items = self._validator.require_list_and_key(items, key)
        if len(copied_items) == 0:
            raise InvalidInputError(
                "ошибка[E002]: недопустимый вход QuickSelector; список пуст"
            )

        checked_index = self._validator.require_non_negative_int(index, name="index")
        if checked_index >= len(copied_items):
            raise InvalidInputError(
                f"ошибка[E002]: выход индекса за границы списка; ожидается index < {len(copied_items)}, получено {checked_index}"
            )

        left_bound = 0
        right_bound = len(copied_items) - 1

        while left_bound <= right_bound:
            pivot_index = self._partition(copied_items, left_bound, right_bound, key)
            if pivot_index == checked_index:
                return copied_items[pivot_index]
            if checked_index < pivot_index:
                right_bound = pivot_index - 1
            else:
                left_bound = pivot_index + 1

        return copied_items[checked_index]

    def _partition(
        self,
        items: List[Any],
        left_bound: int,
        right_bound: int,
        key: Optional[Callable[[Any], Any]],
    ) -> int:
        """метод _partition: ставит опорный элемент на место; переносит меньшие и равные влево"""
        pivot_item = items[right_bound]
        pivot_key = pivot_item if key is None else key(pivot_item)
        store_index = left_bound

        for current_index in range(left_bound, right_bound):
            current_item = items[current_index]
            current_key = current_item if key is None else key(current_item)
            if current_key <= pivot_key:
                temp_item = items[store_index]
                items[store_index] = items[current_index]
                items[current_index] = temp_item
                store_index += 1

        temp_item = items[store_index]
        items[store_index] = items[right_bound]
        items[right_bound] = temp_item
        return store_index
