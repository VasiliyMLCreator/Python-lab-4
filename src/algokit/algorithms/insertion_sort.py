"""модуль: algokit.algorithms.insertion_sort объявляет сортировку вставками"""

from typing import Any, Callable, List, Optional

from .base import BaseSorter


class InsertionSorter(BaseSorter):
    """класс InsertionSorter: выполняет стабильную сортировку вставками O(n^2) и возвращает новый список"""

    name: str = "insertion_sort"

    def sort(
        self,
        items: List[Any],
        key: Optional[Callable[[Any], Any]] = None,
    ) -> List[Any]:
        """метод InsertionSorter.sort: сортирует копию списка вставками за O(n^2) в худшем и O(n) в лучшем случае"""
        result = self._validator.require_list_and_key(items, key)
        count = len(result)
        if count <= 1:
            return result

        for current_index in range(1, count):
            current_item = result[current_index]
            current_key = self._extract_key(current_item, key)
            previous_index = current_index - 1

            while previous_index >= 0:
                previous_key = self._extract_key(result[previous_index], key)
                if previous_key <= current_key:
                    break
                result[previous_index + 1] = result[previous_index]
                previous_index -= 1

            result[previous_index + 1] = current_item

        return result
