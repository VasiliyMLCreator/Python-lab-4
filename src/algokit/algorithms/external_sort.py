"""модуль: algokit.algorithms.external_sort объявляет внешнюю сортировку файлов"""

from pathlib import Path
import tempfile
from typing import List, Optional, TextIO

from ..parsers import InputValidator
from .merge_sort import MergeSorter


class ExternalMergeSorter:
    """класс ExternalMergeSorter: сортирует файл с целыми числами через временные части"""

    def __init__(self) -> None:
        """метод ExternalMergeSorter.__init__: создает валидатор и экземпляр MergeSorter"""
        self._validator = InputValidator()
        self._chunk_sorter = MergeSorter()

    def sort_file(
        self,
        input_path: str,
        output_path: str,
        chunk_size: int = 1000,
    ) -> int:
        """метод sort_file: делит файл на отсортированные части и выполняет k-way слияние"""
        checked_chunk_size = self._validator.require_positive_int(
            chunk_size, name="chunk_size"
        )
        source_file = Path(input_path)
        target_file = Path(output_path)
        target_file.parent.mkdir(parents=True, exist_ok=True)

        total_written = 0
        with tempfile.TemporaryDirectory() as temp_dir:
            run_paths = self._create_sorted_runs(
                source_file, Path(temp_dir), checked_chunk_size
            )
            total_written = self._merge_runs(run_paths, target_file)
        return total_written

    def _create_sorted_runs(
        self,
        source_file: Path,
        temp_dir: Path,
        chunk_size: int,
    ) -> List[Path]:
        """метод _create_sorted_runs: читает куски, сортирует через MergeSorter и пишет во временные файлы"""
        run_paths: List[Path] = []
        chunk: List[int] = []
        run_index = 0

        with source_file.open("r", encoding="utf-8") as reader:
            for line in reader:
                text = line.strip()
                if not text:
                    continue
                chunk.append(int(text))
                if len(chunk) >= chunk_size:
                    run_paths.append(self._write_run(chunk, temp_dir, run_index))
                    chunk = []
                    run_index += 1

        if chunk:
            run_paths.append(self._write_run(chunk, temp_dir, run_index))
        return run_paths

    def _write_run(self, chunk: List[int], temp_dir: Path, run_index: int) -> Path:
        """метод _write_run: записывает один отсортированный кусок во временный файл"""
        sorted_chunk = self._chunk_sorter.sort(chunk)
        run_path = temp_dir / f"run_{run_index}.txt"
        with run_path.open("w", encoding="utf-8") as writer:
            for value in sorted_chunk:
                writer.write(f"{value}\n")
        return run_path

    def _merge_runs(self, run_paths: List[Path], target_file: Path) -> int:
        """метод _merge_runs: сливает отсортированные временные файлы по одному числу за шаг"""
        if not run_paths:
            target_file.write_text("", encoding="utf-8")
            return 0

        readers: List[TextIO] = []
        current_values: List[Optional[int]] = []
        written_count = 0

        try:
            for run_path in run_paths:
                reader = run_path.open("r", encoding="utf-8")
                readers.append(reader)
                current_values.append(self._read_next_int(reader))

            with target_file.open("w", encoding="utf-8") as writer:
                while True:
                    min_index = self._find_smallest_head(current_values)
                    if min_index is None:
                        break
                    min_value = current_values[min_index]
                    writer.write(f"{min_value}\n")
                    written_count += 1
                    current_values[min_index] = self._read_next_int(readers[min_index])
        finally:
            for reader in readers:
                reader.close()

        return written_count

    def _read_next_int(self, reader: TextIO) -> Optional[int]:
        """метод _read_next_int: читает следующее целое из файла или возвращает None в конце"""
        line = reader.readline()
        if not line:
            return None
        return int(line.strip())

    def _find_smallest_head(self, heads: List[Optional[int]]) -> Optional[int]:
        """метод _find_smallest_head: возвращает индекс минимального активного значения или None"""
        best_index: Optional[int] = None
        best_value: Optional[int] = None
        for index, value in enumerate(heads):
            if value is None:
                continue
            if best_value is None or value < best_value:
                best_value = value
                best_index = index
        return best_index
