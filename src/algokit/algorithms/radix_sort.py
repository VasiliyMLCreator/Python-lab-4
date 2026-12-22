"""модуль: algokit.algorithms.radix_sort объявляет поразрядную сортировку LSD"""

from typing import Any, Callable, List, Optional

from ..errors import InvalidInputError
from .base import BaseSorter


class RadixSorter(BaseSorter):
    """класс RadixSorter: выполняет поразрядную сортировку LSD по основанию 10 с поддержкой отрицательных чисел"""

    name: str = "radix_sort"

    def sort(
        self,
        items: List[Any],
        key: Optional[Callable[[Any], Any]] = None,
    ) -> List[Any]:
        """метод RadixSorter.sort: сортирует список целых за O(d * (n + 10)) и O(n) памяти без изменения входа"""
        copied_items = self._validator.require_list_and_key(items, key)
        if key is not None:
            raise InvalidInputError(
                "ошибка[E002]: неподдерживаемый параметр key; radix_sort принимает только key=None"
            )
        for value in copied_items:
            if isinstance(value, bool) or not isinstance(value, int):
                raise InvalidInputError(
                    f"ошибка[E002]: недопустимый тип элемента в radix_sort; ожидается int, получено {type(value).__name__}"
                )
        if len(copied_items) <= 1:
            return copied_items

        negative_abs: List[int] = []
        non_negative: List[int] = []
        for value in copied_items:
            if value < 0:
                negative_abs.append(-value)
            else:
                non_negative.append(value)

        sorted_non_negative = self._sort_non_negative(non_negative)
        sorted_negative_abs = self._sort_non_negative(negative_abs)

        result: List[int] = []
        for value in reversed(sorted_negative_abs):
            result.append(-value)
        for value in sorted_non_negative:
            result.append(value)
        return result

    def _sort_non_negative(self, values: List[int]) -> List[int]:
        """метод _sort_non_negative: сортирует целые >= 0 по десятичным разрядам справа налево"""
        if len(values) <= 1:
            return values.copy()

        result = values.copy()
        max_value = result[0]
        for value in result:
            if value > max_value:
                max_value = value

        digit_place = 1
        while max_value // digit_place > 0:
            result = self._counting_pass(result, digit_place)
            digit_place *= 10
        return result

    def _counting_pass(self, values: List[int], digit_place: int) -> List[int]:
        """метод _counting_pass: выполняет стабильный проход сортировки подсчетом по одному разряду"""
        counts = [0] * 10
        for value in values:
            digit = (value // digit_place) % 10
            counts[digit] += 1

        for digit in range(1, 10):
            counts[digit] += counts[digit - 1]

        output = [0] * len(values)
        for index in range(len(values) - 1, -1, -1):
            value = values[index]
            digit = (value // digit_place) % 10
            position = counts[digit] - 1
            output[position] = value
            counts[digit] -= 1
        return output
