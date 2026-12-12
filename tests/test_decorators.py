
"""Тестирование декораторов."""

from src.statisticscli import (
    log_calls,
    count_calls,
    measure_time
)


def test_count_calls():

    @count_calls
    def example():
        return 10

    example()
    example()
    example()

    assert example.calls == 3


def test_log_calls():

    @log_calls
    def example():
        return 20

    assert example() == 20


def test_measure_time():

    @measure_time
    def example():
        return 30

    assert example() == 30


def test_function_name():

    @measure_time
    def example():
        return 40

    assert example.__name__ == "example"
