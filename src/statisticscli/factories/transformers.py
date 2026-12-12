
"""Фабрики фильтров и преобразователей чисел."""


def create_min_filter(min_value):
    """Создаёт фильтр по минимальному значению."""

    def filter_numbers(numbers):
        return [x for x in numbers if x >= min_value]

    return filter_numbers


def create_max_filter(max_value):
    """Создаёт фильтр по максимальному значению."""

    def filter_numbers(numbers):
        return [x for x in numbers if x <= max_value]

    return filter_numbers


def create_multiplier(factor):
    """Создаёт функцию умножения чисел."""

    def multiply(numbers):
        return [x * factor for x in numbers]

    return multiply


def create_rounder(digits):
    """Создаёт функцию округления чисел."""

    def round_numbers(numbers):
        return [round(x, digits) for x in numbers]

    return round_numbers
