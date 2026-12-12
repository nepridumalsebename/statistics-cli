
"""Тестирование системы логирования."""

import logging

import pytest

from src.statisticscli.logger import setup_logging


@pytest.fixture
def logger_environment(tmp_path, monkeypatch):
    """Создаёт временное окружение для тестов."""

    monkeypatch.chdir(tmp_path)

    root = logging.getLogger()
    old_handlers = root.handlers[:]
    old_level = root.level

    yield tmp_path

    for handler in root.handlers[:]:
        root.removeHandler(handler)

        if handler not in old_handlers:
            handler.close()

    root.handlers = old_handlers
    root.setLevel(old_level)


def test_logger_creation(logger_environment):
    logger = setup_logging()

    assert isinstance(logger, logging.Logger)


def test_log_file_creation(logger_environment):
    setup_logging()

    assert (logger_environment / "data/app.log").exists()


def test_logger_level(logger_environment):
    logger = setup_logging()

    assert logger.level == logging.DEBUG


def test_normal_mode(logger_environment):
    logger = setup_logging(verbose=False)

    assert logger.handlers[0].level == logging.INFO


def test_verbose_mode(logger_environment):
    logger = setup_logging(verbose=True)

    assert logger.handlers[0].level == logging.DEBUG


def test_log_message(logger_environment):
    logger = setup_logging()

    logger.info("Test message")

    log_file = logger_environment / "data/app.log"

    assert "Test message" in log_file.read_text(
        encoding="utf-8"
    )
