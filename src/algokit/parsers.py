"""модуль: algokit.parsers объявляет проверки ввода и парсер аргументов CLI"""

import argparse
from typing import Any, Callable, List, Optional

from .errors import InvalidInputError, InvalidTypeError


class InputValidator:
    """класс InputValidator: проверяет типы и числовые диапазоны аргументов до выполнения"""

    def require_non_negative_int(self, value: Any, name: str = "value") -> int:
        """метод require_non_negative_int: отклоняет bool, не-int и отрицательные числа"""
        if isinstance(value, bool) or not isinstance(value, int):
            raise InvalidTypeError(
                f"ошибка[E003]: неверный тип аргумента {name}; ожидается int, получено {type(value).__name__}"
            )
        if value < 0:
            raise InvalidInputError(
                f"ошибка[E002]: недопустимое значение {name}; ожидается целое >= 0, получено {value}"
            )
        return value

    def require_positive_int(self, value: Any, name: str = "value") -> int:
        """метод require_positive_int: отклоняет bool, не-int и значения <= 0"""
        checked_value = self.require_non_negative_int(value, name=name)
        if checked_value == 0:
            raise InvalidInputError(
                f"ошибка[E002]: недопустимое значение {name}; ожидается целое > 0, получено 0"
            )
        return checked_value

    def require_list_and_key(
        self,
        items: Any,
        key: Optional[Callable[[Any], Any]],
    ) -> List[Any]:
        """метод require_list_and_key: отклоняет вход не типа list или невызываемый key и возвращает копию"""
        if not isinstance(items, list):
            raise InvalidTypeError(
                f"ошибка[E003]: неверный тип аргумента items; ожидается list, получено {type(items).__name__}"
            )
        if key is not None and not callable(key):
            raise InvalidTypeError(
                f"ошибка[E003]: неверный тип аргумента key; ожидается вызываемый объект или None, получено {type(key).__name__}"
            )
        return items.copy()


class RussianHelpFormatter(argparse.HelpFormatter):
    def add_usage(self, usage, actions, groups, prefix=None):
        super().add_usage(usage, actions, groups, prefix="использование: ")


class CommandLineParser:
    """класс CommandLineParser: разбирает аргументы командной строки для запуска замеров"""

    def __init__(self) -> None:
        """метод CommandLineParser.__init__: настраивает парсер argparse для algokit"""
        self._parser = argparse.ArgumentParser(
            prog="algokit",
            description="программа: выполняет замеры сортировок и выводит отчёт в формате Markdown или CSV",
            usage="%(prog)s [параметры]",
            add_help=False,
            formatter_class=RussianHelpFormatter,
        )
        self._parser._optionals.title = "параметры"
        self._parser.add_argument(
            "-h", "--help", action="help", help="справка: выводит описание программы и завершает работу"
        )
        self._parser.add_argument(
            "--repeats",
            type=int,
            default=5,
            help="замеры: число повторов для каждого случая; по умолчанию 5",
        )
        self._parser.add_argument(
            "--seed",
            type=int,
            default=42,
            help="генерация: начальное значение для воспроизводимости наборов данных; по умолчанию 42",
        )
        self._parser.add_argument(
            "--sizes",
            type=int,
            nargs="+",
            default=[100, 1000, 10000],
            help="замеры: размеры входных данных; по умолчанию 100 1000 10000",
        )
        self._parser.add_argument(
            "--format",
            choices=["markdown", "csv"],
            default="markdown",
            help="отчёт: формат вывода; по умолчанию markdown",
        )
        self._parser.add_argument(
            "--output",
            type=str,
            default="",
            help="отчёт: путь к файлу для сохранения; необязательный параметр",
        )

    def parse(self, args: Optional[List[str]] = None) -> argparse.Namespace:
        """метод CommandLineParser.parse: возвращает пространство имен с аргументами CLI"""
        return self._parser.parse_args(args)
