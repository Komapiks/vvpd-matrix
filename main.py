"""Практическая работа № 4. Работа с ветками в Git.

Программа работы с двумерным массивом: размер, создание, просмотр и
функции а-д. Вариант 10.
"""
import random
import sys

MIN_SIZE, MAX_SIZE = 1, 10
MAX_VALUE = 100
VERSION = '0.1'

matrix = []
rows = 0
cols = 0


def read_line(prompt):
    """Читает строку без проверки."""
    return _ask(prompt)


ACTIONS = [
    ('5', 'выход', None),
]


def main():
    """Главное меню программы."""
    while True:
        print('\n=== Двумерный массив, вариант 10 ===')
        for key, title, _ in ACTIONS:
            print('  %s - %s' % (key, title))
        choice = read_line('Выбор: ')
        for key, title, handler in ACTIONS:
            if choice != key:
                continue
            if handler is None:
                print('Завершение работы.')
                return
            if handler():
                return
            break
        else:
            print('  Ошибка: неизвестный пункт меню.')

    return


if __name__ == '__main__':
    main()
