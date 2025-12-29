# process_data.py - основной скрипт для обработки данных
import json
import sys

# Импортируем необходимые функции из пакета lab_python_fp
from lab_python_fp.field import field
from lab_python_fp.unique import Unique
from lab_python_fp.print_result import print_result
from lab_python_fp.cm_timer import cm_timer_1
from lab_python_fp.gen_random import gen_random


if len(sys.argv) > 1:
    path = sys.argv[1]
else:
    test_data = [
        {"job-name": "Программист C#", "salary": 150000},
        {"job-name": "Программист Python", "salary": 180000},
        {"job-name": "Аналитик данных", "salary": 120000},
        {"job-name": "программист Java", "salary": 160000},
        {"job-name": "Дизайнер", "salary": 90000},
        {"job-name": "Программист JavaScript", "salary": 140000},
        {"job-name": "менеджер проекта", "salary": 110000},
        {"job-name": "Программист C++", "salary": 170000}
    ]

    # Сохраняем тестовые данные в файл
    path = "test_data.json"
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(test_data, f, ensure_ascii=False, indent=2)
    print(f"Создан тестовый файл {path}")

with open(path, encoding='utf-8') as f:
    data = json.load(f)


@print_result
def f1(arg):
    professions = list(field(arg, 'job-name'))
    unique_professions = Unique(professions, ignore_case=True)
    return sorted(unique_professions, key=lambda x: x.lower())


@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith('программист'), arg))


@print_result
def f3(arg):
    return list(map(lambda x: f"{x} с опытом Python", arg))


@print_result
def f4(arg):
    salaries = list(gen_random(len(arg), 100000, 200000))
    return [f"{profession}, зарплата {salary} руб." for profession, salary in zip(arg, salaries)]


if __name__ == '__main__':
    print("=" * 60)
    print("Обработка данных о профессиях")
    print("=" * 60)

    with cm_timer_1():
        print("\nВыполнение цепочки функций:")
        print("-" * 40)
        result = f4(f3(f2(f1(data))))

    print("\n" + "=" * 60)
    print("Обработка завершена!")
    print("=" * 60)
