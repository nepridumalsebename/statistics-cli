
"""Калькулятор статистики."""

from .analyzers import StatisticsAnalyzer
from .pipeline import Pipeline
from .factories import (
    create_min_filter,
    create_max_filter,
    create_multiplier,
    create_rounder
)
from .decorators import (
    log_calls,
    count_calls,
    measure_time
)

__version__ = "1.0.0"

__all__ = [
    "StatisticsAnalyzer",
    "Pipeline",
    "create_min_filter",
    "create_max_filter",
    "create_multiplier",
    "create_rounder",
    "log_calls",
    "count_calls",
    "measure_time"
]
