
"""Тестирование конвейера обработки."""

import pytest

from src.statisticscli import (
    Pipeline,
    create_min_filter,
    create_multiplier
)


def test_pipeline():
    pipeline = Pipeline()

    pipeline.add_step(create_min_filter(20))
    pipeline.add_step(create_multiplier(2))

    assert pipeline.run([10, 20, 30]) == [40, 60]


def test_empty_pipeline():
    pipeline = Pipeline()

    assert pipeline.run([10, 20]) == [10, 20]


def test_pipeline_length():
    pipeline = Pipeline()

    pipeline.add_step(create_multiplier(2))

    assert len(pipeline) == 1
    assert isinstance(str(pipeline), str)
    assert pipeline([10]) == [20]


def test_invalid_step():
    pipeline = Pipeline()

    with pytest.raises(TypeError):
        pipeline.add_step(123)
