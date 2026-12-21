"""Локальные тесты семинара 3.

Положите этот файл рядом с ноутбуком и выполните в ноутбуке:

    from lab03_tests import test_task1, test_task2, test_task3, test_task4, test_task5

Решение — функция, которая получает данные параметрами и возвращает
ответ через ``return``. Тест вызывает её на наборе входов и сравнивает
результат. Если решение не пройдено, тест показывает вызов, ожидаемый
ответ и то, что вернула функция.

Задачи:
1. ``task1(n, k, stalls)`` — коровы в стойла;
2. ``task2(n, x, y)`` — два ксерокса;
3. ``task3(text)`` — вложенность тегов;
4. ``task4(a, k, m)`` — максимальная сумма пары с очередью;
5. ``task5(n, k)`` — число сочетаний через стек.

Упражнения 1 и 2 (деление пополам и класс SortedSetOnList) тестов здесь
не имеют: их проверяют глазами.
"""

from __future__ import annotations

import inspect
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


# --- задача 1: коровы в стойла ----------------------------------------------

def _big_cows_case():
    n = 10000
    k = 5000
    stalls = list(range(n))
    return 2, n, k, stalls


_TASK1 = [
    (9, 6, 3, [2, 5, 7, 11, 15, 20]),
    (99, 3, 2, [1, 2, 100]),
    (8, 5, 3, [0, 4, 8, 12, 16]),
    (4, 10, 3, list(range(10))),
    (101, 4, 2, [1, 100, 101, 102]),
    _big_cows_case(),
]


def test_task1(fn):
    return _run("Задача 1 (коровы в стойла)", fn, _TASK1)


# --- задача 2: два ксерокса -------------------------------------------------

_TASK2 = [
    (3, 4, 1, 1),
    (4, 5, 1, 2),
    (3, 1, 3, 5),
    (2, 2, 1, 1),
    (2, 3, 1, 1),
    (21, 10, 3, 5),
    (91, 100, 1, 10),
    (2, 2, 10, 1),
    (8, 5, 2, 3),
    (100000001, 200000000, 1, 1),
]


def test_task2(fn):
    return _run("Задача 2 (очень лёгкая задача)", fn, _TASK2)


# --- задача 3: вложенность тегов --------------------------------------------

def _big_tags_case():
    half = 20000
    text = " ".join(["<a>"] * half + ["текст"] + ["</a>"] * half)
    return True, text


_TASK3 = [
    (True, "<a> <b> Hello </b> </a>"),
    (False, "<a> <b> Hello </a> </b>"),
    (True, "Hello"),
    (True, ""),
    (True, "<a> </a>"),
    (False, "<a> </b> </a>"),
    (True, "<a> <a> </a> </a>"),
    (False, "<a> <b> </b>"),
    (False, "</a> <a> </a>"),
    (True, "<a> <b> </b> </a> <c> </c>"),
    (True, "<h1> заголовок </h1>"),
    (False, "<a> <b> </c> </b> </a>"),
    _big_tags_case(),
]


def test_task3(fn):
    return _run("Задача 3 (вложенность тегов)", fn, _TASK3)


# --- задача 4: пара с очередью ----------------------------------------------

def _big_pair_case():
    half = 100000
    return 1000, [1] * half + [999] * half, 1000, half


_TASK4 = [
    (5, [1, 2, 3, 4], 5, 2),
    (6, [1, 2, 3, 4], 6, 2),
    (9, [1, 5, 2, 4], 3, 2),
    (-1, [1, 2], 5, 2),
    (5, [1, 2, 3], 5, 1),
    (-1, [1, 2, 3], 5, 3),
    (8, [4, 4, 4], 8, 1),
    (10, [2, 3, 4, 7], 5, 2),
    (50, [10, 20, 30], 10, 1),
    (0, [0, 5, 0], 7, 1),
    _big_pair_case(),
]


def test_task4(fn):
    return _run("Задача 4 (пара с очередью)", fn, _TASK4)


# --- задача 5: сочетания через стек -----------------------------------------

_TASK5 = [
    (1, 1, 1),
    (1, 0, 0),
    (10, 5, 2),
    (1, 5, 0),
    (1, 5, 5),
    (0, 5, -1),
    (0, 5, 6),
    (252, 10, 5),
    (184756, 20, 10),
    (5200300, 25, 12),
]


def test_task5(fn):
    return _run("Задача 5 (сочетания через стек)", fn, _TASK5)
