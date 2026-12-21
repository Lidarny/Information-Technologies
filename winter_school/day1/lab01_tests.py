"""Локальные тесты семинара 1.

Положите этот файл рядом с ноутбуком и выполните в ноутбуке:

    from lab01_tests import test_task1, test_task2, test_task3, test_task4, test_task5, test_task6

Решение — функция, которая получает данные параметрами и возвращает
ответ через ``return``:

    def task2(a):
        n = len(a)
        ...
        return ...

    test_task2(task2)

Тест вызывает функцию на наборе аргументов и сравнивает возвращённое
значение с ожидаемым. Если решение не пройдено, тест показывает вызов,
ожидаемый ответ и то, что вернула функция. В файле нет решений: только
аргументы и ответы. Для задачи 3 принимается любая пара индексов
с нужной суммой.
"""

from __future__ import annotations

import inspect
import random
import signal
import traceback

TIMEOUT = 20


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


def _run(title, fn, cases, check=None, expectation=None):
    """Проверить случаи вида (ожидаемый ответ, аргументы вызова...)."""
    for number, case in enumerate(cases, start=1):
        expected, args = case[0], case[1:]
        try:
            got = _invoke(fn, args)
        except _Timeout:
            print(f"{title}: не пройдено на тесте {number} из {len(cases)}")
            print(f"  решение не уложилось в {TIMEOUT} секунд")
            return False
        except Exception:
            print(f"{title}: не пройдено на тесте {number} из {len(cases)}")
            print(f"  решение упало с ошибкой:\n{traceback.format_exc(limit=2)}")
            return False
        ok = check(args, got) if check else _same(got, expected)
        if not ok:
            print(f"{title}: не пройдено на тесте {number} из {len(cases)}")
            print(f"  вызов:     {_call_text(fn, args)}")
            if expectation is not None:
                print(f"  ждали:     {expectation}")
            else:
                print(f"  ждали:     {_preview(expected)}")
            print(f"  получили:  {_preview(got)}")
            return False
    print(f"{title}: пройдено {len(cases)} из {len(cases)}")
    return True


# --- задача 1: FizzBuzz ------------------------------------------------------

_TASK1 = [
    (["1"], 1),
    (["1", "2", "Fizz"], 3),
    (["1", "2", "Fizz", "4", "Buzz"], 5),
    (
        ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8",
         "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"],
        15,
    ),
]


def test_task1(fn):
    return _run("Задача 1 (FizzBuzz)", fn, _TASK1)


# --- задача 2: самое редкое значение -----------------------------------------

def _big_frequency_case():
    n = 30000
    values = [i % 1001 for i in range(n)]
    # 30000 = 29 * 1001 + 971: значения 0..970 встречаются 30 раз,
    # 971..1000 — 29 раз; реже всех встречается 971.
    return 971, values


_TASK2 = [
    (2, [3, 1, 3, 2, 1, 3]),
    (7, [7, 7, 7, 7, 7]),
    (5, [0, 1000, 0, 5]),
    (0, [0]),
    (0, [1000, 0, 1000]),
    (1, [1, 2, 2, 3, 3, 3]),
    (1, [5, 4, 3, 2, 1]),
    (8, [9, 9, 8, 8]),
    _big_frequency_case(),
]


def test_task2(fn):
    return _run("Задача 2 (самое редкое значение)", fn, _TASK2)


# --- задача 3: пара с суммой S ----------------------------------------------

def _big_pair_case():
    n = 30000
    values = list(range(n))
    target = values[-2] + values[-1]
    return (n - 1, n), values, target


_TASK3 = [
    ((1, 2), [2, 7, 11, 15], 9),
    ((2, 3), [2, 7, 11, 15], 18),
    ((4, 5), [1, 2, 3, 4, 4], 8),
    ((1, 2), [2, 3], 5),
    ((2, 4), [-3, -1, 0, 1, 3, 5], 0),
    ((1, 2), [5, 5, 5], 10),
    _big_pair_case(),
]


def _check_pair(args, got):
    """Проверить пару индексов для задачи 3."""
    a, target = args
    if not isinstance(got, (tuple, list)) or len(got) != 2:
        return False
    i, j = got
    if not (isinstance(i, int) and not isinstance(i, bool)):
        return False
    if not (isinstance(j, int) and not isinstance(j, bool)):
        return False
    if not (1 <= i < j <= len(a)):
        return False
    return a[i - 1] + a[j - 1] == target


def test_task3(fn):
    return _run(
        "Задача 3 (пара с суммой S)",
        fn,
        _TASK3,
        check=_check_pair,
        expectation="любую верную пару i < j с суммой S",
    )


# --- задача 4: сумма на отрезках --------------------------------------------

def _big_prefix_case():
    n = 30000
    q = 30000
    rng = random.Random(20261215)
    values = [1] * n
    queries = []
    expected = []
    for _ in range(q):
        left = rng.randint(1, n)
        right = rng.randint(left, n)
        queries.append((left, right))
        expected.append(right - left + 1)
    return expected, values, queries


_TASK4 = [
    ([1, 9, 15], [1, 2, 3, 4, 5], [(1, 1), (2, 4), (1, 5)]),
    ([2, 10], [-5, 10, -3], [(1, 3), (2, 2)]),
    ([7], [7], [(1, 1)]),
    ([4, 2, 1, 2], [1, 1, 1, 1], [(1, 4), (2, 3), (1, 1), (3, 4)]),
    _big_prefix_case(),
]


def test_task4(fn):
    return _run("Задача 4 (сумма на отрезках)", fn, _TASK4)


# --- задача 5: окно длины k -------------------------------------------------

def _big_window_case():
    n = 30000
    k = 15000
    windows = n - k + 1
    return [k] * windows, [1] * n, k


_TASK5 = [
    ([6, 9, 12], [1, 2, 3, 4, 5], 3),
    ([2], [2, -1, 2, -1], 4),
    ([7, 0, 7, 0, 7, 0], [7, 0, 7, 0, 7, 0], 1),
    ([15], [1, 2, 3, 4, 5], 5),
    ([-2, -2], [-1, -1, -1], 2),
    _big_window_case(),
]


def test_task5(fn):
    return _run("Задача 5 (окно длины k)", fn, _TASK5)


# --- задача 6: прибавления на отрезках --------------------------------------

def _big_difference_case():
    n = 30000
    q = 30000
    operations = [(left, n, 1) for left in range(1, q + 1)]
    # Каждая позиция p покрыта отрезками с началом не правее неё: их min(p, q).
    expected = list(range(1, n + 1))
    return expected, n, operations


_TASK6 = [
    ([2, 3, 3, 1, 1], 5, [(1, 3, 2), (2, 5, 1)]),
    ([5, 2, 6, 6], 4, [(1, 4, 5), (2, 2, -3), (3, 4, 1)]),
    ([0, 0, 0], 3, [(2, 3, 0)]),
    ([5], 1, [(1, 1, 5)]),
    _big_difference_case(),
]


def test_task6(fn):
    return _run("Задача 6 (прибавления на отрезках)", fn, _TASK6)
