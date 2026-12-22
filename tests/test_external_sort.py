"""модуль: tests.test_external_sort объявляет тесты для внешней сортировки файлов"""

from pathlib import Path
import tempfile
import unittest

from algokit import DatasetGenerator, ExternalMergeSorter


class TestExternalMergeSorter(unittest.TestCase):
    """класс TestExternalMergeSorter: проверяет внешнюю сортировку файла из нескольких частей"""

    def test_sort_file_with_multiple_runs(self) -> None:
        """метод test_sort_file_with_multiple_runs: проверяет сортировку файла при малом chunk_size"""
        generator = DatasetGenerator(seed=555)
        values = generator.make_random(85, low=-200, high=200)

        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "input.txt"
            output_path = Path(temp_dir) / "output.txt"
            input_path.write_text(
                "\n".join(str(value) for value in values) + "\n",
                encoding="utf-8",
            )

            sorter = ExternalMergeSorter()
            written_count = sorter.sort_file(
                str(input_path),
                str(output_path),
                chunk_size=10,
            )

            lines = output_path.read_text(encoding="utf-8").strip().splitlines()
            sorted_values = [int(line) for line in lines]

            self.assertEqual(written_count, len(values))
            self.assertEqual(sorted_values, sorted(values))

    def test_sort_empty_file(self) -> None:
        """метод test_sort_empty_file: проверяет создание пустого выходного файла для пустого входа"""
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "empty.txt"
            output_path = Path(temp_dir) / "sorted.txt"
            input_path.write_text("", encoding="utf-8")

            sorter = ExternalMergeSorter()
            written_count = sorter.sort_file(
                str(input_path),
                str(output_path),
                chunk_size=5,
            )

            self.assertEqual(written_count, 0)
            self.assertEqual(output_path.read_text(encoding="utf-8"), "")


if __name__ == "__main__":
    unittest.main()
