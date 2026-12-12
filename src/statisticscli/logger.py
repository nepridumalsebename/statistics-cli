
"""Настройка логирования программы."""

import logging
from pathlib import Path


def setup_logging(verbose=False):
    """Настраивает вывод журнала в консоль и файл."""

    Path("data").mkdir(exist_ok=True)

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    logger.handlers.clear()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    console = logging.StreamHandler()

    if verbose:
        console.setLevel(logging.DEBUG)
    else:
        console.setLevel(logging.INFO)

    console.setFormatter(formatter)

    file_handler = logging.FileHandler(
        "data/app.log",
        mode="a",
        encoding="utf-8"
    )

    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console)
    logger.addHandler(file_handler)

    return logger
