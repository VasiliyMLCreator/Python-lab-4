"""модуль: algokit.__main__ предоставляет точку входа CLI для запуска замеров"""

from typing import List, Optional

from .analysis import BenchmarkRunner
from .parsers import CommandLineParser
from .report import BenchmarkReport


def main(argv: Optional[List[str]] = None) -> int:
    """функция main: разбирает аргументы, выполняет замеры и выводит или сохраняет отчет"""
    parser = CommandLineParser()
    options = parser.parse(argv)

    runner = BenchmarkRunner(
        sizes=options.sizes,
        repeats=options.repeats,
        seed=options.seed,
    )
    rows = runner.run()

    reporter = BenchmarkReport()
    if options.format == "csv":
        report_text = reporter.to_csv(rows)
    else:
        report_text = reporter.to_markdown(rows)

    if options.output:
        reporter.save_text(report_text, options.output)
    else:
        print(report_text)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
