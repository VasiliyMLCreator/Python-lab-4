"""модуль: tests.test_sorting объявляет тесты для сортировок вставками и слиянием"""

import unittest
from typing import List, Tuple

from algokit import (
    BaseSorter,
    DatasetGenerator,
    InsertionSorter,
    InvalidTypeError,
    MergeSorter,
)


class TestSorters(unittest.TestCase):
    """класс TestSorters: проверяет работу InsertionSorter и MergeSorter"""

    def setUp(self) -> None:
        """метод setUp: создает обе сортировки и локальный генератор с seed"""
        self.sorters: List[BaseSorter] = [InsertionSorter(), MergeSorter()]
        self.generator = DatasetGenerator(seed=12345)

    def test_empty_list(self) -> None:
        """метод test_empty_list: проверяет возврат нового пустого списка при пустом входе"""
        for sorter in self.sorters:
            source: List[int] = []
            result = sorter.sort(source)
            self.assertEqual(result, [])
            self.assertIsNot(result, source)

    def test_single_element(self) -> None:
        """метод test_single_element: проверяет сортировку списка из одного элемента"""
        for sorter in self.sorters:
            source = [42]
            result = sorter.sort(source)
            self.assertEqual(result, [42])
            self.assertIsNot(result, source)

    def test_sorted_and_reversed(self) -> None:
        """метод test_sorted_and_reversed: проверяет сортировку отсортированного и обратного списков"""
        sorted_input = [1, 2, 3, 4, 5]
        reversed_input = [5, 4, 3, 2, 1]
        for sorter in self.sorters:
            self.assertEqual(sorter.sort(sorted_input), [1, 2, 3, 4, 5])
            self.assertEqual(sorter.sort(reversed_input), [1, 2, 3, 4, 5])

    def test_duplicates(self) -> None:
        """метод test_duplicates: проверяет сохранение и порядок дубликатов"""
        source = [3, 1, 2, 3, 1, 1, 2, 0, 3]
        expected = sorted(source)
        for sorter in self.sorters:
            self.assertEqual(sorter.sort(source), expected)

    def test_negative_numbers(self) -> None:
        """метод test_negative_numbers: проверяет сортировку отрицательных и положительных чисел"""
        source = [-5, 10, -100, 0, -5, 3, 1]
        expected = sorted(source)
        for sorter in self.sorters:
            self.assertEqual(sorter.sort(source), expected)

    def test_random_arrays_match_reference(self) -> None:
        """метод test_random_arrays_match_reference: сверяет результат со встроенным sorted"""
        for size in [10, 50, 120]:
            source = self.generator.make_random(size, low=-500, high=500)
            original_copy = source.copy()
            expected = sorted(source)
            for sorter in self.sorters:
                result = sorter.sort(source)
                self.assertEqual(result, expected)
                self.assertEqual(source, original_copy)

    def test_input_not_mutated(self) -> None:
        """метод test_input_not_mutated: проверяет, что исходный список не меняется"""
        source = [9, -2, 7, 4, 0, -8]
        snapshot = source.copy()
        for sorter in self.sorters:
            _ = sorter.sort(source)
            self.assertEqual(source, snapshot)

    def test_invalid_types_raise_error(self) -> None:
        """метод test_invalid_types_raise_error: проверяет отклонение не-list и невызываемого key"""
        for sorter in self.sorters:
            with self.assertRaises(InvalidTypeError):
                sorter.sort((3, 2, 1))  # type: ignore[arg-type]
            with self.assertRaises(InvalidTypeError):
                sorter.sort([3, 2, 1], key=123)  # type: ignore[arg-type]

    def test_key_parameter(self) -> None:
        """метод test_key_parameter: проверяет сортировку строк по длине через key"""
        words = ["banana", "fig", "apple", "kiwi", "a"]
        expected = sorted(words, key=len)
        for sorter in self.sorters:
            self.assertEqual(sorter.sort(words, key=len), expected)

    def test_stability(self) -> None:
        """метод test_stability: проверяет сохранение порядка элементов с равным ключом"""
        items: List[Tuple[int, str]] = [
            (2, "first_two"),
            (1, "first_one"),
            (2, "second_two"),
            (1, "second_one"),
            (3, "only_three"),
            (2, "third_two"),
        ]
        expected = [
            (1, "first_one"),
            (1, "second_one"),
            (2, "first_two"),
            (2, "second_two"),
            (2, "third_two"),
            (3, "only_three"),
        ]
        for sorter in self.sorters:
            result = sorter.sort(items, key=lambda pair: pair[0])
            self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
