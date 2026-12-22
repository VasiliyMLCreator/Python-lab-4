"""модуль: algokit.algorithms.merge_sort объявляет сортировку слиянием"""

from typing import Any, Callable, List, Optional

from .base import BaseSorter


class MergeSorter(BaseSorter):
    """класс MergeSorter: выполняет стабильную сортировку слиянием O(n log n) с доп. памятью O(n)"""

    name: str = "merge_sort"

    def sort(
        self,
        items: List[Any],
        key: Optional[Callable[[Any], Any]] = None,
    ) -> List[Any]:
        """метод MergeSorter.sort: сортирует копию списка слиянием за O(n log n) без изменения входа"""
        copied_items = self._validator.require_list_and_key(items, key)
        if len(copied_items) <= 1:
            return copied_items
        return self._split_and_sort(copied_items, key)

    def _split_and_sort(
        self,
        items: List[Any],
        key: Optional[Callable[[Any], Any]],
    ) -> List[Any]:
        """метод _split_and_sort: рекурсивно делит список пополам и сливает отсортированные части"""
        count = len(items)
        if count <= 1:
            return items

        middle_index = count // 2
        left_half = self._split_and_sort(items[:middle_index], key)
        right_half = self._split_and_sort(items[middle_index:], key)
        return self._merge_sorted_halves(left_half, right_half, key)

    def _merge_sorted_halves(
        self,
        left_half: List[Any],
        right_half: List[Any],
        key: Optional[Callable[[Any], Any]],
    ) -> List[Any]:
        """метод _merge_sorted_halves: сливает две отсортированные части стабильно через сравнение <="""
        merged_items: List[Any] = []
        left_index = 0
        right_index = 0
        left_count = len(left_half)
        right_count = len(right_half)

        while left_index < left_count and right_index < right_count:
            left_item = left_half[left_index]
            right_item = right_half[right_index]
            left_key = self._extract_key(left_item, key)
            right_key = self._extract_key(right_item, key)

            if left_key <= right_key:
                merged_items.append(left_item)
                left_index += 1
            else:
                merged_items.append(right_item)
                right_index += 1

        while left_index < left_count:
            merged_items.append(left_half[left_index])
            left_index += 1

        while right_index < right_count:
            merged_items.append(right_half[right_index])
            right_index += 1

        return merged_items
