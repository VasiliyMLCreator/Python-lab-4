"""модуль: algokit.generators объявляет генераторы тестовых наборов с seed"""

import random
from typing import List, Optional

from .parsers import InputValidator


class DatasetGenerator:
    """класс DatasetGenerator: формирует списки через локальный экземпляр random.Random"""

    def __init__(self, seed: Optional[int] = None) -> None:
        """метод DatasetGenerator.__init__: инициализирует изолированный генератор"""
        self._seed = seed
        self._random = random.Random(seed)
        self._validator = InputValidator()

    @property
    def seed(self) -> Optional[int]:
        """метод seed: возвращает значение seed, заданное для генератора"""
        return self._seed

    def reset(self, seed: Optional[int] = None) -> None:
        """метод reset: сбрасывает локальное состояние генератора без изменения глобального"""
        if seed is not None:
            self._seed = seed
        self._random = random.Random(self._seed)

    def make_random(
        self,
        size: int,
        low: int = -1000,
        high: int = 1000,
    ) -> List[int]:
        """метод make_random: создает список случайных целых чисел в диапазоне [low, high]"""
        self._validator.require_non_negative_int(size, name="size")
        result: List[int] = []
        for _ in range(size):
            result.append(self._random.randint(low, high))
        return result

    def make_sorted(self, size: int) -> List[int]:
        """метод make_sorted: создает список по возрастанию [0, 1, ..., size - 1]"""
        self._validator.require_non_negative_int(size, name="size")
        return list(range(size))

    def make_reversed(self, size: int) -> List[int]:
        """метод make_reversed: создает список по убыванию [size - 1, ..., 1, 0]"""
        self._validator.require_non_negative_int(size, name="size")
        return list(range(size - 1, -1, -1))

    def make_nearly_sorted(self, size: int, swaps: Optional[int] = None) -> List[int]:
        """метод make_nearly_sorted: создает отсортированный список и выполняет несколько обменов"""
        self._validator.require_non_negative_int(size, name="size")
        result = self.make_sorted(size)
        if size <= 1:
            return result

        if swaps is None:
            swap_count = max(1, size // 20)
        else:
            swap_count = self._validator.require_non_negative_int(swaps, name="swaps")

        for _ in range(swap_count):
            first_index = self._random.randint(0, size - 1)
            second_index = self._random.randint(0, size - 1)
            temp_value = result[first_index]
            result[first_index] = result[second_index]
            result[second_index] = temp_value

        return result

    def make_many_duplicates(self, size: int, unique_count: int = 5) -> List[int]:
        """метод make_many_duplicates: создает список из небольшого числа повторяющихся значений"""
        self._validator.require_non_negative_int(size, name="size")
        self._validator.require_positive_int(unique_count, name="unique_count")
        result: List[int] = []
        for _ in range(size):
            result.append(self._random.randint(0, unique_count - 1))
        return result

    def make_by_type(self, dataset_type: str, size: int) -> List[int]:
        """метод make_by_type: вызывает нужный генератор по строковому имени типа набора"""
        if dataset_type == "random":
            return self.make_random(size)
        if dataset_type == "sorted":
            return self.make_sorted(size)
        if dataset_type == "reversed":
            return self.make_reversed(size)
        if dataset_type == "nearly_sorted":
            return self.make_nearly_sorted(size)
        if dataset_type == "many_duplicates":
            return self.make_many_duplicates(size)
        raise ValueError(
            f"ошибка[E002]: неизвестный тип набора данных; получено '{dataset_type}'"
        )
