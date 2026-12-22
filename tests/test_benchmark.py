"""модуль: tests.test_benchmark объявляет тесты для замеров времени и отчетов"""

import unittest

from algokit import BenchmarkReport, BenchmarkRunner


class TestBenchmark(unittest.TestCase):
    """класс TestBenchmark: проверяет запуск замеров и формирование отчетов"""

    def test_runner_and_report_formats(self) -> None:
        """метод test_runner_and_report_formats: проверяет генерацию таблиц Markdown и CSV"""
        runner = BenchmarkRunner(
            dataset_types=["random", "sorted"],
            sizes=[10, 20],
            repeats=5,
            seed=42,
        )
        rows = runner.run()
        self.assertEqual(len(rows), 2 * 2 * 2)

        reporter = BenchmarkReport()
        markdown = reporter.to_markdown(rows)
        csv_text = reporter.to_csv(rows)

        self.assertIn("insertion_sort", markdown)
        self.assertIn("merge_sort", markdown)
        self.assertIn("algorithm_name,dataset_type,size,repeats", csv_text)


if __name__ == "__main__":
    unittest.main()
