
"""Проверка работы калькулятора и фабрик."""

from src.statisticscli import StatisticsAnalyzer
from src.statisticscli.factories import (
    create_min_filter,
    create_max_filter,
    create_multiplier,
    create_rounder
)


if __name__ == "__main__":
    analyzer = StatisticsAnalyzer.from_txt("data/input.txt")

    numbers = analyzer.numbers

    print("Исходные данные:", numbers)

    numbers = create_min_filter(20)(numbers)
    numbers = create_max_filter(40)(numbers)
    numbers = create_multiplier(2)(numbers)
    numbers = create_rounder(2)(numbers)

    print("После обработки:", numbers)

    result = StatisticsAnalyzer(numbers)

    for name, value in result.calculate().items():
        print(f"{name}: {value:.2f}")

    print("Вызовов calculate:", result.calculate.calls)
