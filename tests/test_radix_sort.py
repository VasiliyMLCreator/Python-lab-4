"""модуль: tests.test_radix_sort объявляет property-based тесты для RadixSorter"""

from collections import Counter
import unittest

from algokit import (
    DatasetGenerator,
    InvalidInputError,
    InvalidTypeError,
    MergeSorter,
    RadixSorter,
)


class TestRadixSorterPropertyBased(unittest.TestCase):
    """класс TestRadixSorterPropertyBased: проверяет инварианты на случайных входах"""

    def setUp(self) -> None:
        """метод setUp: создает RadixSorter, MergeSorter и генератор с seed"""
        self.sorter = RadixSorter()
        self.merge_sorter = MergeSorter()
        self.generator = DatasetGenerator(seed=314159)

    def test_edge_cases_and_errors(self) -> None:
        """метод test_edge_cases_and_errors: проверяет пустой список, отрицательные числа и ошибки ввода"""
        self.assertEqual(self.sorter.sort([]), [])
        self.assertEqual(self.sorter.sort([-7]), [-7])
        self.assertEqual(
            self.sorter.sort([-100, 0, 5, -5, -100, 12, 0]),
            [-100, -100, -5, 0, 0, 5, 12],
        )
        with self.assertRaises(InvalidInputError):
            self.sorter.sort([1, 2, 3], key=abs)
        with self.assertRaises(InvalidInputError):
            self.sorter.sort([1, "2", 3])  # type: ignore[list-item]
        with self.assertRaises(InvalidTypeError):
            self.sorter.sort((3, 2, 1))  # type: ignore[arg-type]

    def test_radix_sort_invariants_over_100_cases(self) -> None:
        """метод test_radix_sort_invariants_over_100_cases: проверяет порядок и перестановку на 100 входах"""
        for _ in range(100):
            size = self.generator.make_random(1, low=0, high=120)[0]
            source = self.generator.make_random(size, low=-10000, high=10000)
            snapshot = source.copy()

            result = self.sorter.sort(source)
            self.assertEqual(source, snapshot)
            self.assertEqual(len(result), len(source))
            self.assertEqual(Counter(result), Counter(source))

            for index in range(len(result) - 1):
                self.assertLessEqual(result[index], result[index + 1])

            self.assertEqual(self.sorter.sort(result), result)
            self.assertEqual(result, self.merge_sorter.sort(source))


if __name__ == "__main__":
    unittest.main()
