"""модуль: tests.test_generators объявляет тесты для генератора тестовых наборов"""

import random
import unittest

from algokit import DatasetGenerator


class TestDatasetGenerator(unittest.TestCase):
    """класс TestDatasetGenerator: проверяет воспроизводимость и типы генерируемых наборов"""

    def test_same_seed_produces_identical_output(self) -> None:
        """метод test_same_seed_produces_identical_output: проверяет совпадение списков для seed=99"""
        gen_a = DatasetGenerator(seed=99)
        gen_b = DatasetGenerator(seed=99)
        self.assertEqual(gen_a.make_random(50), gen_b.make_random(50))
        self.assertEqual(gen_a.make_nearly_sorted(50), gen_b.make_nearly_sorted(50))
        self.assertEqual(
            gen_a.make_many_duplicates(50, unique_count=4),
            gen_b.make_many_duplicates(50, unique_count=4),
        )

    def test_different_seeds_produce_different_output(self) -> None:
        """метод test_different_seeds_produce_different_output: проверяет различие списков для seed 1 и 2"""
        gen_a = DatasetGenerator(seed=1)
        gen_b = DatasetGenerator(seed=2)
        self.assertNotEqual(gen_a.make_random(50), gen_b.make_random(50))

    def test_does_not_touch_global_random_state(self) -> None:
        """метод test_does_not_touch_global_random_state: проверяет неизменность глобального состояния random"""
        random.seed(777)
        expected_state = random.getstate()

        generator = DatasetGenerator(seed=42)
        _ = generator.make_random(30)
        _ = generator.make_nearly_sorted(30)
        _ = generator.make_many_duplicates(30)

        self.assertEqual(random.getstate(), expected_state)

    def test_dataset_shapes(self) -> None:
        """метод test_dataset_shapes: проверяет отсортированный, обратный и дублирующийся наборы"""
        generator = DatasetGenerator(seed=7)
        self.assertEqual(generator.make_sorted(5), [0, 1, 2, 3, 4])
        self.assertEqual(generator.make_reversed(5), [4, 3, 2, 1, 0])
        duplicates = generator.make_many_duplicates(50, unique_count=3)
        self.assertEqual(len(duplicates), 50)
        self.assertTrue(set(duplicates).issubset({0, 1, 2}))


if __name__ == "__main__":
    unittest.main()
