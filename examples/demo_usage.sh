
#!/bin/bash

set -e

cd "$(dirname "$0")/.."

echo "Обычная статистика"
python main.py --input data/input.txt --mode stats

echo "Фильтрация чисел"
python main.py --input data/input.txt --mode process --min 20 --max 40

echo "Умножение чисел"
python main.py --input data/input.txt --mode process --multiply 2

echo "Сохранение результата"
python main.py --input data/input.txt --output data/output.json

echo "Подробное логирование"
python main.py --input data/input.txt --verbose
