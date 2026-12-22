"""модуль: tests.test_quickselect объявляет тесты для алгоритма QuickSelector"""

import unittest

from algokit import DatasetGenerator, InvalidInputError, InvalidTypeError, QuickSelector


class TestQuickSelector(unittest.TestCase):
    """класс TestQuickSelector: проверяет поиск k-го элемента и обработку ошибок"""

    def setUp(self) -> None:
        """метод setUp: создает QuickSelector и генератор с seed"""
        self.selector = QuickSelector()
        self.generator = DatasetGenerator(seed=2025)

    def test_select_matches_sorted_index(self) -> None:
        """метод test_select_matches_sorted_index: проверяет все индексы на списке с дубликатами"""
        source = [7, -3, 2, 7, 0, -10, 2, 5]
        snapshot = source.copy()
        expected = sorted(source)
        for index, value in enumerate(expected):
            self.assertEqual(self.selector.select(source, index), value)
        self.assertEqual(source, snapshot)

    def test_select_with_key(self) -> None:
        """метод test_select_with_key: проверяет выбор слова по порядку длины через key"""
        words = ["banana", "fig", "apple", "a", "kiwi"]
        self.assertEqual(self.selector.select(words, 0, key=len), "a")
        self.assertEqual(self.selector.select(words, 4, key=len), "banana")

    def test_select_errors(self) -> None:
        """метод test_select_errors: проверяет отклонение пустого списка, неверного индекса и не-list"""
        with self.assertRaises(InvalidInputError):
            self.selector.select([], 0)
        with self.assertRaises(InvalidInputError):
            self.selector.select([1, 2, 3], 3)
        with self.assertRaises(InvalidInputError):
            self.selector.select([1, 2, 3], -1)
        with self.assertRaises(InvalidTypeError):
            self.selector.select((1, 2, 3), 0)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
