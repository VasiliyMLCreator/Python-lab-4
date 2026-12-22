"""модуль: algokit.report объявляет форматы вывода отчетов CSV и Markdown"""

import csv
import io
from pathlib import Path
from typing import List

from .models import BenchmarkRow


class BenchmarkReport:
    """класс BenchmarkReport: преобразует записи BenchmarkRow в таблицу Markdown или CSV"""

    def to_markdown(self, rows: List[BenchmarkRow]) -> str:
        """метод to_markdown: форматирует строки замеров в таблицу Markdown"""
        lines: List[str] = [
            "| Algorithm | Dataset | Size | Repeats | Mean (s) | Min (s) | Max (s) |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
        for row in rows:
            line = (
                f"| {row.algorithm_name} "
                f"| {row.dataset_type} "
                f"| {row.size} "
                f"| {row.repeats} "
                f"| {row.mean_seconds:.6f} "
                f"| {row.min_seconds:.6f} "
                f"| {row.max_seconds:.6f} |"
            )
            lines.append(line)
        return "\n".join(lines)

    def to_csv(self, rows: List[BenchmarkRow]) -> str:
        """метод to_csv: форматирует строки замеров в текст CSV"""
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow([
            "algorithm_name",
            "dataset_type",
            "size",
            "repeats",
            "mean_seconds",
            "min_seconds",
            "max_seconds",
        ])
        for row in rows:
            writer.writerow([
                row.algorithm_name,
                row.dataset_type,
                row.size,
                row.repeats,
                f"{row.mean_seconds:.6f}",
                f"{row.min_seconds:.6f}",
                f"{row.max_seconds:.6f}",
            ])
        return buffer.getvalue()

    def save_text(self, content: str, output_path: str) -> Path:
        """метод save_text: записывает текст отчета в файл в кодировке UTF-8"""
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content + "\n", encoding="utf-8")
        return path
