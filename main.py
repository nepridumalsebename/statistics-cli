
"""Проверка работы конвейера обработки."""

from src.statisticscli import (
    StatisticsAnalyzer,
    Pipeline,
    create_min_filter,
    create_max_filter,
    create_multiplier,
    create_rounder
)


if __name__ == "__main__":
    analyzer = StatisticsAnalyzer.from_txt("data/input.txt")

    print("Исходные данные:", analyzer.numbers)

    pipeline = Pipeline()

    pipeline.add_step(create_min_filter(20))
    pipeline.add_step(create_max_filter(40))
    pipeline.add_step(create_multiplier(2))
    pipeline.add_step(create_rounder(2))

    print(pipeline)

    numbers = pipeline(analyzer.numbers)

    print("После обработки:", numbers)

    result = StatisticsAnalyzer(numbers)

    for name, value in result.calculate().items():
        print(f"{name}: {value:.2f}")

    print("Вызовов calculate:", result.calculate.calls)
