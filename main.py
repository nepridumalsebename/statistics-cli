"""Точка входа в программу."""

from src.statisticscli import StatisticsAnalyzer


if __name__ == "__main__":
    analyzer = StatisticsAnalyzer.from_txt("data/input.txt")

    print(analyzer)

    for name, value in analyzer.calculate().items():
        print(f"{name}: {value:.2f}")
