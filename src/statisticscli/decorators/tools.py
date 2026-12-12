
"""Декораторы для контроля работы функций."""

import logging
import time
from functools import wraps


logger = logging.getLogger(__name__)


def log_calls(func):
    """Записывает вызов функции в журнал."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info("Вызов функции %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Подсчитывает количество вызовов функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0

    return wrapper


def measure_time(func):
    """Измеряет время выполнения функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        logger.debug(
            "%s выполнена за %.6f сек.",
            func.__name__,
            end - start
        )

        return result

    return wrapper
