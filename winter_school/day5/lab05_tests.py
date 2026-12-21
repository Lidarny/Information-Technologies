"""Локальные тесты семинара 5.

Положите этот файл рядом с ноутбуком и выполните в ноутбуке:

    from lab05_tests import test_task1, test_task2, test_task3, test_task4, test_task5

Задачи:

1. ``task1(codes, bits)`` — декодирование префиксного кода;
2. ``task2(bills)`` — сдача в лимонадной лавке;
3. ``task3(operations, queries)`` — цвета дощечек после раскраски;
4. ``task4(n)`` — последовательности без двух единиц подряд;
5. ``task5(grid)`` — максимальная стоимость маршрута.

Все решения — функции, которые получают данные параметрами и
возвращают ответ через ``return``:

    def task1(codes, bits):
        ...
        return ...

    test_task1(task1)

Тест вызывает функцию на наборе входов и сравнивает результат
с ожидаемым. Если проверка не пройдена, тест показывает вызов,
ожидаемый ответ и то, что вернулось. В файле нет решений:
только аргументы, проверки и ожидаемые результаты.
"""

from __future__ import annotations

import copy
import inspect
import signal
import traceback

TIMEOUT = 1200


class _Timeout(BaseException):
    """Отдельный класс, чтобы ``except Exception`` в решении его не съел."""


def _on_alarm(signum, frame):
    raise _Timeout()


def _invoke(fn, args, timeout=TIMEOUT):
    """Вызвать решение с данными аргументами и вернуть результат."""
    alarm_set = hasattr(signal, "SIGALRM")
    if alarm_set:
        signal.signal(signal.SIGALRM, _on_alarm)
        signal.alarm(timeout)
    try:
        return fn(*args)
    finally:
        if alarm_set:
            signal.alarm(0)


def _preview(value, limit=120):
    text = repr(value)
    return text if len(text) <= limit else text[:limit] + " …"


def _same(got, expected):
    if isinstance(expected, list):
        if not isinstance(got, (list, tuple)) or len(got) != len(expected):
            return False
        return all(_same(g, e) for g, e in zip(got, expected))
    if isinstance(expected, bool):
        return isinstance(got, bool) and got == expected
    if isinstance(expected, int):
        return isinstance(got, int) and not isinstance(got, bool) and got == expected
    return got == expected


def _call_text(fn, args):
    try:
        names = list(inspect.signature(fn).parameters)
    except (TypeError, ValueError):
        names = []
    parts = []
    for index, value in enumerate(args):
        name = names[index] if index < len(names) else f"arg{index + 1}"
        parts.append(f"{name}={_preview(value)}")
    return f"{getattr(fn, '__name__', 'функция')}({', '.join(parts)})"


def _run(title, fn, cases):
    """Проверить случаи вида (ожидаемый ответ, аргументы вызова...)."""
    for number, case in enumerate(cases, start=1):
        expected, args = case[0], case[1:]
        try:
            got = _invoke(fn, copy.deepcopy(args))
        except _Timeout:
            print(f"{title}: не пройдено на тесте {number} из {len(cases)}")
            print(f"  решение не уложилось в {TIMEOUT} секунд")
            return False
        except Exception:
            print(f"{title}: не пройдено на тесте {number} из {len(cases)}")
            print(f"  решение упало с ошибкой:\n{traceback.format_exc(limit=2)}")
            return False
        if not _same(got, expected):
            print(f"{title}: не пройдено на тесте {number} из {len(cases)}")
            print(f"  вызов:     {_call_text(fn, args)}")
            print(f"  ждали:     {_preview(expected)}")
            print(f"  получили:  {_preview(got)}")
            return False
    print(f"{title}: пройдено {len(cases)} из {len(cases)}")
    return True


# --- задача 1: декодирование префиксного кода -------------------------------

def _large_decode_case():
    codes = {'a': '0', 'b': '10', 'c': '110', 'd': '111'}
    message = 'abcd' * 250
    bits = ''.join(codes[ch] for ch in message)
    return message, codes, bits


_TASK1 = [
    ('abc', {'a': '0', 'b': '10', 'c': '11'}, '01011'),
    ('', {'a': '0', 'b': '10', 'c': '11'}, ''),
    ('xxx', {'x': '0'}, '000'),
    ('abcd', {'a': '00', 'b': '01', 'c': '10', 'd': '11'}, '00011011'),
    ('acbd', {'a': '0', 'b': '10', 'c': '110', 'd': '111'}, '011010111'),
    (
        'abcdef',
        {'a': '00', 'b': '010', 'c': '011', 'd': '10', 'e': '110', 'f': '111'},
        '0001001110110111',
    ),
    _large_decode_case(),
]


def test_task1(fn):
    return _run("Задача 1 (декодирование префиксного кода)", fn, _TASK1)


# --- задача 2: сдача в лимонадной лавке ------------------------------------

_TASK2 = [
    (True, [5, 5, 5, 10, 20]),
    (False, [5, 5, 10, 10, 20]),
    (True, [5]),
    (False, [10]),
    (True, [5, 5, 10]),
    (True, [5, 5, 10, 10]),
    (False, [5, 10, 20]),
    (True, [5, 5, 5, 10, 10, 20]),
    (False, [5, 5, 5, 10, 10, 10, 20]),
    (True, [5] * 20000 + [10, 20]),
    (False, [5] * 10000 + [10] * 10000 + [20] * 10000),
]


def test_task2(fn):
    return _run("Задача 2 (сдача в лимонадной лавке)", fn, _TASK2)


# --- задача 3: раскраска прямой ---------------------------------------------

def _large_paint_case():
    operations = [(i * 10, i * 10 + 5, i % 5 + 1) for i in range(1000)]
    queries = [i * 10 + 3 for i in range(1000)]
    expected = [i % 5 + 1 for i in range(1000)]
    return expected, operations, queries


_TASK3 = [
    ([2, 1], [(4, 6, 2), (7, 19, 6), (13, 15, 1)], [5, 14]),
    ([0, 0, 0], [], [1, 2, 3]),
    ([1, 2, 2, 2], [(1, 3, 1), (2, 4, 2)], [1, 2, 3, 4]),
    ([0, 5, 0], [(1, 1, 5)], [0, 1, 2]),
    ([7, 0], [(10**9, 10**9, 7)], [10**9, 10**9 - 1]),
    ([1, 2, 2, 3, 1], [(1, 5, 1), (2, 3, 2), (4, 4, 3)], [1, 2, 3, 4, 5]),
    ([2, 2, 2], [(1, 10, 1), (1, 10, 2)], [1, 5, 10]),
    ([2, 5, 2], [(1, 5, 2), (3, 3, 5)], [1, 3, 1]),
    ([5, 0, 5], [(1, 3, 5), (2, 2, 0)], [1, 2, 3]),
    _large_paint_case(),
]


def test_task3(fn):
    return _run("Задача 3 (раскраска прямой)", fn, _TASK3)


# --- задача 4: последовательности без двух единиц подряд --------------------

_TASK4 = [
    (2, 1),
    (3, 2),
    (5, 3),
    (8, 4),
    (13, 5),
    (144, 10),
    (17711, 20),
    (267914296, 40),
    (7540113804746346429, 90),
    (927372692193078999176, 100),
]


def test_task4(fn):
    return _run("Задача 4 (последовательности без двух единиц)", fn, _TASK4)


# --- задача 5: максимальная стоимость маршрута ------------------------------

def _large_path_case():
    grid = [[(i * 3 + j * 5) % 7 for j in range(100)] for i in range(100)]
    return 790, grid


_TASK5 = [
    (9, [[1, 1, 2, 1], [2, 2, 1, 1], [2, 1, 2, 1]]),
    (5, [[5]]),
    (6, [[1, 2, 3]]),
    (6, [[1], [2], [3]]),
    (8, [[1, 2], [3, 4]]),
    (0, [[0, 0, 0], [0, 0, 0]]),
    (102, [[1, 0, 0], [0, 0, 100], [0, 0, 1]]),
    (12, [[1, 3, 1], [1, 5, 1], [4, 2, 1]]),
    (5050, [[i for i in range(1, 101)]]),
    (5050, [[i] for i in range(1, 101)]),
    (19900, [[100] * 100 for _ in range(100)]),
    _large_path_case(),
]


def test_task5(fn):
    return _run("Задача 5 (максимальная стоимость маршрута)", fn, _TASK5)
