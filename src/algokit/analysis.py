"""модуль: algokit.analysis объявляет исполнитель замеров без учета генерации входа"""

import time
from typing import List, Optional

from .algorithms import BaseSorter, InsertionSorter, MergeSorter
from .generators import DatasetGenerator
from .models import BenchmarkRow
from .parsers import InputValidator


DEFAULT_DATASET_TYPES: List[str] = [
    "random",
    "sorted",
    "reversed",
    "nearly_sorted",
    "many_duplicates",
]


class BenchmarkRunner:
    """класс BenchmarkRunner: замеряет сортировки на независимых копиях подготовленных списков"""

    def __init__(
        self,
        sorters: Optional[List[BaseSorter]] = None,
        dataset_types: Optional[List[str]] = None,
        sizes: Optional[List[int]] = None,
        repeats: int = 5,
        seed: int = 42,
    ) -> None:
        """метод BenchmarkRunner.__init__: проверяет число повторов и сохраняет настройки"""
        validator = InputValidator()
        self._repeats = validator.require_positive_int(repeats, name="repeats")
        self._seed = seed
        self._sorters = sorters if sorters is not None else [
            InsertionSorter(),
            MergeSorter(),
        ]
        self._dataset_types = (
            dataset_types if dataset_types is not None else list(DEFAULT_DATASET_TYPES)
        )
        self._sizes = sizes if sizes is not None else [100, 1000, 10000]

    def run(self) -> List[BenchmarkRow]:
        """метод BenchmarkRunner.run: генерирует вход до таймера и возвращает записи замеров"""
        rows: List[BenchmarkRow] = []

        for size in self._sizes:
            for dataset_type in self._dataset_types:
                generator = DatasetGenerator(seed=self._seed)
                base_input = generator.make_by_type(dataset_type, size)

                for sorter in self._sorters:
                    row = self._measure_single_case(
                        sorter=sorter,
                        dataset_type=dataset_type,
                        size=size,
                        base_input=base_input,
                    )
                    rows.append(row)

        return rows

    def _measure_single_case(
        self,
        sorter: BaseSorter,
        dataset_type: str,
        size: int,
        base_input: List[int],
    ) -> BenchmarkRow:
        """метод _measure_single_case: запускает сортировку на новой копии на каждом повторе"""
        durations: List[float] = []

        for _ in range(self._repeats):
            input_copy = base_input.copy()
            start_time = time.perf_counter()
            sorter.sort(input_copy)
            end_time = time.perf_counter()
            durations.append(end_time - start_time)

        total_time = 0.0
        for duration in durations:
            total_time += duration

        mean_time = total_time / len(durations)
        return BenchmarkRow(
            algorithm_name=sorter.name,
            dataset_type=dataset_type,
            size=size,
            repeats=self._repeats,
            mean_seconds=mean_time,
            min_seconds=min(durations),
            max_seconds=max(durations),
        )
