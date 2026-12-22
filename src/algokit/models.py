"""модуль: algokit.models объявляет структуры данных и записи замеров"""

from dataclasses import dataclass
from typing import Any, List

from .errors import EmptyStructureError


class Stack:
    """класс Stack: реализует контейнер LIFO и выбрасывает EmptyStructureError при пустом доступе"""

    def __init__(self) -> None:
        """метод Stack.__init__: создает пустой внутренний список хранения"""
        self._items: List[Any] = []

    def push(self, item: Any) -> None:
        """метод Stack.push: добавляет элемент на вершину стека за амортизированное O(1)"""
        self._items.append(item)

    def pop(self) -> Any:
        """метод Stack.pop: удаляет и возвращает верхний элемент; выбрасывает ошибку[E001], если стек пуст"""
        if self.is_empty():
            raise EmptyStructureError(
                "ошибка[E001]: контейнер Stack пуст; извлечение элемента невозможно"
            )
        return self._items.pop()

    def peek(self) -> Any:
        """метод Stack.peek: возвращает верхний элемент без удаления; выбрасывает ошибку[E001], если стек пуст"""
        if self.is_empty():
            raise EmptyStructureError(
                "ошибка[E001]: контейнер Stack пуст; просмотр вершины невозможен"
            )
        return self._items[-1]

    def is_empty(self) -> bool:
        """метод Stack.is_empty: возвращает True, если внутреннее хранилище пусто"""
        return len(self._items) == 0

    def __len__(self) -> int:
        """метод Stack.__len__: возвращает текущее количество элементов в стеке"""
        return len(self._items)

    def __bool__(self) -> bool:
        """метод Stack.__bool__: возвращает True, если в стеке есть хотя бы один элемент"""
        return len(self._items) > 0


@dataclass(frozen=True)
class BenchmarkRow:
    """класс BenchmarkRow: хранит неизменяемую запись с результатами одного замера"""

    algorithm_name: str
    dataset_type: str
    size: int
    repeats: int
    mean_seconds: float
    min_seconds: float
    max_seconds: float
