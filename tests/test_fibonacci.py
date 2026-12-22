"""модуль: tests.test_fibonacci объявляет тесты для калькулятора Фибоначчи"""

import unittest

from algokit import FibonacciCalculator, InvalidInputError, InvalidTypeError


class TestFibonacciCalculator(unittest.TestCase):
    """класс TestFibonacciCalculator: проверяет итеративный и рекурсивный расчет Фибоначчи"""

    def setUp(self) -> None:
        """метод setUp: создает экземпляр калькулятора перед каждым тестом"""
        self.calculator = FibonacciCalculator()

    def test_known_values(self) -> None:
        """метод test_known_values: сверяет значения F(0)..F(10) с эталонной последовательностью"""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for index, value in enumerate(expected):
            self.assertEqual(self.calculator.compute_iterative(index), value)
            self.assertEqual(self.calculator.compute_recursive(index), value)

    def test_negative_input_raises_error(self) -> None:
        """метод test_negative_input_raises_error: проверяет отклонение отрицательного индекса с ошибкой E002"""
        with self.assertRaises(InvalidInputError):
            self.calculator.compute_iterative(-1)
        with self.assertRaises(InvalidInputError):
            self.calculator.compute_recursive(-5)

    def test_invalid_type_raises_error(self) -> None:
        """метод test_invalid_type_raises_error: проверяет отклонение float, str, bool и None с ошибкой E003"""
        bad_values = [3.5, "4", True, False, None]
        for bad_value in bad_values:
            with self.assertRaises(InvalidTypeError):
                self.calculator.compute_iterative(bad_value)  # type: ignore[arg-type]
            with self.assertRaises(InvalidTypeError):
                self.calculator.compute_recursive(bad_value)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
