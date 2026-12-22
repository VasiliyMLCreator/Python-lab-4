"""модуль: tests.run_tests находит и запускает все тестовые модули проекта"""

from pathlib import Path
import sys
import unittest


def run_all_tests() -> int:
    """функция run_all_tests: загружает все файлы test_*.py из папки tests и возвращает код завершения"""
    tests_dir = Path(__file__).resolve().parent
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(tests_dir), pattern="test_*.py")
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    if result.wasSuccessful():
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())
