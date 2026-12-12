
"""Профилирование калькулятора статистики."""

import cProfile
import pstats
import timeit

from src.statisticscli import (
    StatisticsAnalyzer,
    Pipeline,
    create_min_filter,
    create_max_filter,
    create_multiplier
)


numbers = list(range(1, 10001))


def stats_mode():
    """Обычный статистический анализ."""

    analyzer = StatisticsAnalyzer(numbers)
    return analyzer.calculate()


def process_mode():
    """Обработка данных и статистический анализ."""

    pipeline = Pipeline()

    pipeline.add_step(create_min_filter(2000))
    pipeline.add_step(create_max_filter(8000))
    pipeline.add_step(create_multiplier(2))

    result = pipeline(numbers)

    analyzer = StatisticsAnalyzer(result)
    return analyzer.calculate()


def profile_function(func):
    """Выводит пять функций с наибольшим временем."""

    profiler = cProfile.Profile()

    profiler.enable()
    func()
    profiler.disable()

    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative")
    stats.print_stats(5)


if __name__ == "__main__":

    print("Количество чисел:", len(numbers))

    print("\n=== cProfile: режим stats ===")
    profile_function(stats_mode)

    print("\n=== cProfile: режим process ===")
    profile_function(process_mode)

    print("\n=== Сравнение timeit ===")

    repeats = 100

    stats_time = timeit.timeit(
        stats_mode,
        number=repeats
    )

    process_time = timeit.timeit(
        process_mode,
        number=repeats
    )

    print(f"Количество запусков: {repeats}")

    print(f"Stats: {stats_time:.6f} сек.")
    print(f"Process: {process_time:.6f} сек.")

    print(f"Среднее stats: {stats_time / repeats:.6f} сек.")
    print(f"Среднее process: {process_time / repeats:.6f} сек.")

    if stats_time < process_time:
        print("Режим stats быстрее")
    else:
        print("Режим process быстрее")
