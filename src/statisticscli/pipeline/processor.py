
"""Конвейер обработки числовых данных."""

from ..decorators import log_calls, measure_time


class Pipeline:
    """Последовательная обработка данных."""

    def __init__(self):
        self._steps = []

    def add_step(self, func):
        """Добавляет функцию в конвейер."""

        if not callable(func):
            raise TypeError("Шаг должен быть функцией")

        self._steps.append(func)
        return self

    @log_calls
    @measure_time
    def run(self, numbers):
        """Выполняет все шаги обработки."""

        result = list(numbers)

        for step in self._steps:
            result = step(result)

        return result

    def __len__(self):
        """Возвращает количество шагов."""

        return len(self._steps)

    def __str__(self):
        """Возвращает описание конвейера."""

        return f"Конвейер обработки: {len(self)} шагов"

    def __call__(self, numbers):
        """Запускает конвейер как функцию."""

        return self.run(numbers)
