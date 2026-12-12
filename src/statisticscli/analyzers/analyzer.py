
"""Модуль статистического анализа числовых данных."""

import statistics
import json
import math
from ..decorators import log_calls, count_calls, measure_time
from pathlib import Path


class StatisticsAnalyzer:
    """Класс для вычисления статистических показателей."""

    def __init__(self, numbers: list[float]):
        self._numbers = [float(x) for x in numbers]

        if not self._numbers:
            raise ValueError("Список чисел пуст")

        if not all(math.isfinite(x) for x in self._numbers):
            raise ValueError("Числа должны быть конечными")

    @property
    def numbers(self):
        return self._numbers.copy()

    def __len__(self):
        return len(self._numbers)

    def __str__(self):
        return f"Калькулятор статистики: {len(self)} чисел"

    def __repr__(self):
        return f"StatisticsAnalyzer({self._numbers!r})"

    def __iter__(self):
        return iter(self._numbers)

    def __call__(self):
        return self.calculate()

    @classmethod
    def from_txt(cls, path):
        """Создание объекта из TXT-файла."""
        text = Path(path).read_text(encoding="utf-8")
        numbers = text.replace(",", " ").split()
        return cls(numbers)

    @classmethod
    def from_json(cls, path):
        """Создание объекта из JSON-файла."""
        text = Path(path).read_text(encoding="utf-8")
        numbers = json.loads(text)

        if not isinstance(numbers, list):
            raise ValueError("JSON должен содержать список чисел")

        return cls(numbers)


    @count_calls
    @log_calls
    @measure_time
    def calculate(self):
        """Вычисление статистических показателей."""

        minimum = min(self._numbers)
        maximum = max(self._numbers)
        variance = statistics.pvariance(self._numbers)

        return {
            "count": len(self),
            "sum": sum(self._numbers),
            "mean": statistics.mean(self._numbers),
            "median": statistics.median(self._numbers),
            "min": minimum,
            "max": maximum,
            "range": maximum - minimum,
            "variance": variance,
            "std_dev": math.sqrt(variance)
        }
