
"""Тестирование фабрик-замыканий."""

from src.statisticscli import (
    create_min_filter,
    create_max_filter,
    create_multiplier,
    create_rounder
)


def test_min_filter():
    func = create_min_filter(20)

    assert func([10, 20, 30]) == [20, 30]


def test_max_filter():
    func = create_max_filter(20)

    assert func([10, 20, 30]) == [10, 20]


def test_multiplier():
    func = create_multiplier(2)

    assert func([10, 20, 30]) == [20, 40, 60]


def test_rounder():
    func = create_rounder(2)

    assert func([1.234, 2.3456]) == [1.23, 2.35]


def test_empty_filter():
    func = create_min_filter(100)

    assert func([10, 20, 30]) == []


def test_closure():
    first = create_multiplier(2)
    second = create_multiplier(3)

    assert first([10]) == [20]
    assert second([10]) == [30]
