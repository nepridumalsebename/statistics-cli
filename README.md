# Statistics CLI — Калькулятор статистики

## Описание проекта

Statistics CLI — консольная утилита для обработки числовых данных и вычисления статистических показателей, разработанная на языке Python.

Проект является итоговой работой за первый семестр и демонстрирует применение навыков, полученных в ходе лабораторных работ.

## Возможности программы

- Чтение числовых данных из TXT и JSON.
- Вычисление среднего арифметического.
- Вычисление медианы и суммы.
- Определение минимального и максимального значения.
- Вычисление размаха, дисперсии и стандартного отклонения.
- Фильтрация числовых данных.
- Умножение и округление чисел.
- Сохранение результатов в JSON.
- Логирование событий и ошибок.
- Автоматическое тестирование.
- Профилирование производительности.

## Используемые технологии

- Python 3.14
- argparse
- pathlib
- logging
- statistics
- functools
- json
- pytest
- pytest-cov
- cProfile
- timeit
- Git и GitHub

## Структура проекта

```
statistics-cli/
├── data/
│   └── input.txt
├── src/
│   └── statisticscli/
│       ├── analyzers/
│       │   └── analyzer.py
│       ├── decorators/
│       │   └── tools.py
│       ├── factories/
│       │   └── transformers.py
│       ├── pipeline/
│       │   └── processor.py
│       ├── __init__.py
│       └── logger.py
├── tests/
│   ├── test_analyzers.py
│   ├── test_decorators.py
│   ├── test_factories.py
│   └── test_pipeline.py
├── examples/
├── main.py
├── profiling.py
├── requirements.txt
├── README.md
├── REPORT.md
└── LICENSE
```

## Установка

Клонирование репозитория:

```bash
git clone https://github.com/nepridumalsebename/statistics-cli.git
cd statistics-cli
```

Создание виртуального окружения:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Установка зависимостей:

```bash
python -m pip install -r requirements.txt
```

## Формат входных данных

Программа поддерживает текстовые файлы TXT и файлы JSON.

Пример TXT:

```text
10
20
30
40
50
```

Пример JSON:

```json
[10, 20, 30, 40, 50]
```

## Примеры запуска

Получение справки:

```bash
python main.py --help
```

Вычисление статистики:

```bash
python main.py --input data/input.txt --mode stats
```

Фильтрация данных:

```bash
python main.py --input data/input.txt --mode process --min 20 --max 40
```

Фильтрация и умножение:

```bash
python main.py --input data/input.txt --mode process --min 20 --max 40 --multiply 2
```

Сохранение результата:

```bash
python main.py --input data/input.txt --output data/output.json
```

Запуск с подробным логированием:

```bash
python main.py --input data/input.txt --verbose
```

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| --input | Путь к входному файлу |
| --output | Путь к выходному JSON-файлу |
| --mode | Режим работы: stats или process |
| --min | Минимальное значение |
| --max | Максимальное значение |
| --multiply | Множитель чисел |
| --round | Количество знаков округления |
| --verbose | Подробное логирование |
| --help | Справка по программе |

## Коды завершения

| Код | Описание |
|---|---|
| 0 | Успешное выполнение |
| 1 | Ошибка работы с файлом |
| 2 | Ошибка аргументов |
| 3 | Ошибка входных данных |

## Логирование

Для ведения журнала используется стандартный модуль logging.

Поддерживаются уровни DEBUG, INFO, WARNING и ERROR.

Журнал событий сохраняется в файле data/app.log.

## Тестирование

Запуск автоматических тестов:

```bash
python -m pytest -v
```

Проверка покрытия:

```bash
python -m pytest --cov=src/statisticscli --cov-report=term-missing
```

Результаты проведённого тестирования:

- Количество тестов: 24.
- Успешно пройдено: 24.
- Провалено: 0.
- Покрытие пакета: 85%.
- Время выполнения: 0.56 секунды.

## Профилирование

Запуск измерений производительности:

```bash
python profiling.py
```

Профилирование выполнено на наборе из 10 000 чисел. Каждый режим запускался 100 раз.

| Режим | Общее время | Среднее время |
|---|---:|---:|
| Stats | 4.342016 с | 0.043420 с |
| Process | 1.678788 с | 0.016788 с |

В проведённом эксперименте режим Process оказался быстрее за счёт уменьшения количества анализируемых чисел после фильтрации.

## Автор

Матвей Чемисов

Пермский государственный национальный исследовательский университет.

Направление: 09.03.03 Прикладная информатика.

Курс: 1.

Группа: ИТ-5-2026.

GitHub: https://github.com/nepridumalsebename

Репозиторий: https://github.com/nepridumalsebename/statistics-cli

## Лицензия

MIT License.