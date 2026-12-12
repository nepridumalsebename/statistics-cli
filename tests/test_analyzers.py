
"""Тестирование статистического анализатора."""

import pytest

from src.statisticscli import StatisticsAnalyzer


def test_mean():
    analyzer = StatisticsAnalyzer([10, 20, 30])
    assert analyzer.calculate()["mean"] == 20


def test_median():
    analyzer = StatisticsAnalyzer([10, 20, 30])
    assert analyzer.calculate()["median"] == 20


def test_sum():
    analyzer = StatisticsAnalyzer([10, 20, 30])
    assert analyzer.calculate()["sum"] == 60



def test_infinite_numbers():
    """Проверка бесконечного числа."""
    with pytest.raises(ValueError):
        StatisticsAnalyzer([10, float("inf")])


def test_invalid_json(tmp_path):
    """Проверка неправильной структуры JSON."""
    file = tmp_path / "invalid.json"
    file.write_text('{"number": 10}', encoding="utf-8")

    with pytest.raises(ValueError):
        StatisticsAnalyzer.from_json(file)


def test_missing_file(tmp_path):
    """Проверка отсутствующего файла."""
    with pytest.raises(FileNotFoundError):
        StatisticsAnalyzer.from_txt(tmp_path / "missing.txt")


def test_min_max():
    analyzer = StatisticsAnalyzer([10, 20, 30])
    result = analyzer.calculate()

    assert result["min"] == 10
    assert result["max"] == 30


def test_empty_list():
    with pytest.raises(ValueError):
        StatisticsAnalyzer([])


def test_magic_methods():
    analyzer = StatisticsAnalyzer([10, 20, 30])

    assert len(analyzer) == 3
    assert list(analyzer) == [10, 20, 30]
    assert analyzer()["mean"] == 20
    assert isinstance(str(analyzer), str)
    assert isinstance(repr(analyzer), str)


def test_from_txt(tmp_path):
    path = tmp_path / "numbers.txt"
    path.write_text("10 20 30", encoding="utf-8")

    analyzer = StatisticsAnalyzer.from_txt(path)

    assert analyzer.numbers == [10, 20, 30]


def test_from_json(tmp_path):
    path = tmp_path / "numbers.json"
    path.write_text("[10, 20, 30]", encoding="utf-8")

    analyzer = StatisticsAnalyzer.from_json(path)

    assert analyzer.numbers == [10, 20, 30]


def test_variance():
    analyzer = StatisticsAnalyzer([10, 20, 30])

    assert analyzer.calculate()["variance"] == pytest.approx(
        66.6666667
    )


def test_encapsulation():
    analyzer = StatisticsAnalyzer([10, 20, 30])

    numbers = analyzer.numbers
    numbers.append(40)

    assert len(analyzer) == 3
