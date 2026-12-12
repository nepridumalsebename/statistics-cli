
"""Консольный интерфейс калькулятора статистики."""

import argparse
import json
import logging
import math
from pathlib import Path

from src.statisticscli import (
    StatisticsAnalyzer,
    Pipeline,
    create_min_filter,
    create_max_filter,
    create_multiplier,
    create_rounder
)

from src.statisticscli.logger import setup_logging


def create_parser():
    """Создаёт аргументы командной строки."""

    parser = argparse.ArgumentParser(
        description="Калькулятор статистики"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Путь к входному TXT или JSON файлу"
    )

    parser.add_argument(
        "--output",
        help="Путь для сохранения результата"
    )

    parser.add_argument(
        "--mode",
        choices=["stats", "process"],
        default="stats",
        help="Режим работы программы"
    )

    parser.add_argument(
        "--min",
        type=float,
        help="Минимальное значение"
    )

    parser.add_argument(
        "--max",
        type=float,
        help="Максимальное значение"
    )

    parser.add_argument(
        "--multiply",
        type=float,
        help="Множитель чисел"
    )

    parser.add_argument(
        "--round",
        type=int,
        help="Количество знаков после запятой"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Подробное логирование"
    )

    return parser


def main():
    """Запускает калькулятор статистики."""

    parser = create_parser()
    args = parser.parse_args()

    setup_logging(args.verbose)
    logger = logging.getLogger(__name__)

    logger.info("Запуск программы")
    logger.info("Режим работы: %s", args.mode)

    try:
        path = Path(args.input)

        for value in (args.min, args.max, args.multiply):
            if value is not None and not math.isfinite(value):
                raise ValueError("Параметры должны быть конечными")

        if args.min is not None and args.max is not None:
            if args.min > args.max:
                raise ValueError("Минимум больше максимума")

        if path.suffix.lower() == ".txt":
            analyzer = StatisticsAnalyzer.from_txt(path)

        elif path.suffix.lower() == ".json":
            analyzer = StatisticsAnalyzer.from_json(path)

        else:
            raise ValueError("Поддерживаются только TXT и JSON")

        numbers = analyzer.numbers

        logger.info("Загружено чисел: %s", len(numbers))

        if args.mode == "process":

            pipeline = Pipeline()

            if args.min is not None:
                pipeline.add_step(
                    create_min_filter(args.min)
                )

            if args.max is not None:
                pipeline.add_step(
                    create_max_filter(args.max)
                )

            if args.multiply is not None:
                pipeline.add_step(
                    create_multiplier(args.multiply)
                )

            if args.round is not None:
                pipeline.add_step(
                    create_rounder(args.round)
                )

            numbers = pipeline(numbers)

            logger.info("Обработка завершена")

        elif any(value is not None for value in (
            args.min, args.max, args.multiply, args.round
        )):
            raise ValueError("Для обработки выберите --mode process")

        if not numbers:
            logger.warning("После обработки не осталось чисел")
            return 3

        result = StatisticsAnalyzer(numbers).calculate()

        print("\nРезультаты статистики:")

        for name, value in result.items():
            print(f"{name}: {value:.2f}")

        if args.output:
            output_path = Path(args.output)

            output_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            output_path.write_text(
                json.dumps(
                    result,
                    indent=4,
                    ensure_ascii=False
                ),
                encoding="utf-8"
            )

            logger.info(
                "Результат сохранён: %s",
                output_path
            )

        logger.info("Программа успешно завершена")

        return 0

    except OSError as error:
        logger.error("Ошибка работы с файлом: %s", error)
        return 1

    except (ValueError, TypeError) as error:
        logger.error("Ошибка данных: %s", error)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
