"""модуль: tests.test_stack объявляет тесты для структуры данных Stack"""

import unittest

from algokit import EmptyStructureError, Stack


class TestStack(unittest.TestCase):
    """класс TestStack: проверяет инвариант LIFO и ошибки пустого контейнера"""

    def test_empty_stack_state_and_errors(self) -> None:
        """метод test_empty_stack_state_and_errors: проверяет ошибку E001 при pop и peek на пустом стеке"""
        stack = Stack()
        self.assertEqual(len(stack), 0)
        self.assertFalse(bool(stack))
        with self.assertRaises(EmptyStructureError):
            stack.pop()
        with self.assertRaises(EmptyStructureError):
            stack.peek()

    def test_push_peek_pop_lifo_invariant(self) -> None:
        """метод test_push_peek_pop_lifo_invariant: проверяет порядок последним пришел первым вышел"""
        stack = Stack()
        stack.push(10)
        stack.push(20)
        stack.push(30)

        self.assertEqual(len(stack), 3)
        self.assertTrue(bool(stack))
        self.assertEqual(stack.peek(), 30)
        self.assertEqual(len(stack), 3)

        self.assertEqual(stack.pop(), 30)
        self.assertEqual(stack.pop(), 20)
        self.assertEqual(stack.pop(), 10)
        self.assertEqual(len(stack), 0)
        self.assertFalse(bool(stack))


if __name__ == "__main__":
    unittest.main()
