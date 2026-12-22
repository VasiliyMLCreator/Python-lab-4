"""модуль: algokit.algorithms.fibonacci объявляет итеративный и рекурсивный расчет Фибоначчи"""

from ..parsers import InputValidator


class FibonacciCalculator:
    """класс FibonacciCalculator: вычисляет числа Фибоначчи итеративно и рекурсивно"""

    def __init__(self) -> None:
        """метод FibonacciCalculator.__init__: создает валидатор для проверки индекса"""
        self._validator = InputValidator()

    def compute_iterative(self, index: int) -> int:
        """метод compute_iterative: вычисляет число Фибоначчи за O(n) и O(1) памяти; проверяет индекс"""
        self._validator.require_non_negative_int(index, name="index")
        if index == 0:
            return 0
        if index == 1:
            return 1

        previous_value = 0
        current_value = 1
        for _ in range(2, index + 1):
            next_value = previous_value + current_value
            previous_value = current_value
            current_value = next_value
        return current_value

    def compute_recursive(self, index: int) -> int:
        """метод compute_recursive: вычисляет число Фибоначчи за O(2^n) и O(n) стека; проверяет индекс"""
        self._validator.require_non_negative_int(index, name="index")
        return self._recursive_step(index)

    def _recursive_step(self, index: int) -> int:
        """метод _recursive_step: обрабатывает базовые случаи 0 и 1 и вызывает себя рекурсивно"""
        if index == 0:
            return 0
        if index == 1:
            return 1
        return self._recursive_step(index - 1) + self._recursive_step(index - 2)
