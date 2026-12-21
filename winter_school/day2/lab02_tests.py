"""Локальные тесты семинара 2.

Положите этот файл рядом с ноутбуком и выполните в ноутбуке:

    from lab02_tests import test_task1, test_task2, test_task3, test_task4, test_task5

Решение — функция, которая получает данные параметрами и возвращает
ответ через ``return``:

    def task1(a):
        ...
        return ...

    test_task1(task1)

В задаче 3 две функции, поэтому тест вызывается так:

    test_task3(task3_f, task3_g)

Тест вызывает функцию на наборе аргументов и сравнивает возвращённое
значение с ожидаемым. Если решение не пройдено, тест показывает вызов,
ожидаемый ответ и то, что вернула функция. В файле нет решений:
только аргументы, проверки и ответы.
"""

from __future__ import annotations

import copy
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
            got = _invoke(fn, copy.deepcopy(args))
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


# --- задача 1: перестановка индексов, сортирующая массив --------------------

def _check_task1(args, got):
    a = args[0]
    if not isinstance(got, list) or len(got) != len(a):
        return False
    if any(not isinstance(i, int) or isinstance(i, bool) for i in got):
        return False
    if sorted(got) != list(range(len(a))):
        return False
    return [a[i] for i in got] == sorted(a)


_TASK1 = [
    ("список индексов, который сортирует массив", [5, 1, 4, 2, 8]),
    ("список индексов, который сортирует массив", [7]),
    ("список индексов, который сортирует массив", []),
    ("список индексов, который сортирует массив", [3, 3, 3, 3]),
    ("список индексов, который сортирует массив", [-5, -1, 0, 0, 2, 3]),
    ("список индексов, который сортирует массив", [5, 4, 3, 2, 1]),
    ("список индексов, который сортирует массив", list(range(1000, 0, -1))),
]


def test_task1(fn):
    return _run(
        "Задача 1 (перестановка индексов)",
        fn,
        _TASK1,
        check=_check_task1,
        expectation="список индексов, который сортирует массив",
    )


# --- задача 2: отрицательные по убыванию, положительные по возрастанию -----

def _check_task2(args, got):
    a = args[0]
    if not isinstance(got, list) or len(got) != len(a):
        return False
    if any(not isinstance(y, int) or isinstance(y, bool) for y in got):
        return False
    if sorted(got) != sorted(a):
        return False
    for x, y in zip(a, got):
        if x == 0:
            if y != 0:
                return False
        elif x < 0:
            if y >= 0:
                return False
        else:
            if y <= 0:
                return False
    positives = [y for y in got if y > 0]
    negatives = [y for y in got if y < 0]
    return positives == sorted(positives) and negatives == sorted(negatives, reverse=True)


_TASK2 = [
    ("нули на месте, отрицательные по убыванию, положительные по возрастанию",
     [-3, 0, 2, -1, 0, 5]),
    ("нули на месте, отрицательные по убыванию, положительные по возрастанию",
     [0, 0, 0]),
    ("нули на месте, отрицательные по убыванию, положительные по возрастанию",
     [-1, -5, -3]),
    ("нули на месте, отрицательные по убыванию, положительные по возрастанию",
     [3, 1, 2]),
    ("нули на месте, отрицательные по убыванию, положительные по возрастанию",
     [5, 0, -2, 0, 3, -7]),
    ("нули на месте, отрицательные по убыванию, положительные по возрастанию",
     []),
    ("нули на месте, отрицательные по убыванию, положительные по возрастанию",
     [(i * 37) % 11 - 5 for i in range(1000)]),
]


def test_task2(fn):
    return _run(
        "Задача 2 (отрицательные и положительные)",
        fn,
        _TASK2,
        check=_check_task2,
        expectation="нули на месте, отрицательные по убыванию, положительные по возрастанию",
    )


# --- задача 3: две взаимно рекурсивные функции ------------------------------

_TASK3_F = [
    (1, 0), (2, 1), (3, 2), (6, 3), (10, 4), (17, 5),
    (30, 6), (53, 7), (93, 8), (163, 9), (286, 10),
]

_TASK3_G = [
    (2, 0), (3, 1), (4, 2), (7, 3), (13, 4), (23, 5),
    (40, 6), (70, 7), (123, 8), (216, 9), (379, 10),
]


def test_task3(fn_f, fn_g):
    ok_f = _run("Задача 3 (F)", fn_f, _TASK3_F)
    ok_g = _run("Задача 3 (G)", fn_g, _TASK3_G)
    return ok_f and ok_g


# --- задача 4: поразрядная сортировка строк LSD -----------------------------

def _encode(index, length):
    digits = []
    for _ in range(length):
        digits.append(chr(ord("a") + index % 26))
        index //= 26
    return "".join(reversed(digits))


def _string_permutation_case(n=1000, length=5):
    expected = [_encode(i, length) for i in range(n)]
    order = [(i * 7919) % n for i in range(n)]
    return expected, [expected[i] for i in order]


_TASK4 = [
    (["aaa", "bob", "cat", "dog", "zoo"],
     ["bob", "aaa", "cat", "dog", "zoo"]),
    (["a", "b", "c"], ["c", "a", "b"]),
    (["aa", "aa", "ab", "ab", "bb"], ["ab", "aa", "ab", "aa", "bb"]),
    (["abca", "abcb", "abcd", "abce", "abcf"],
     ["abcf", "abcb", "abce", "abca", "abcd"]),
    ([], []),
    (["z"], ["z"]),
]


def test_task4(fn):
    cases = list(_TASK4)
    expected, inputs = _string_permutation_case()
    cases.append((expected, inputs))
    return _run("Задача 4 (LSD для строк)", fn, cases)


# --- задача 5: гибрид слияния и пузырька ------------------------------------

def _permutation_case(n=100000):
    order = [(i * 7919) % n for i in range(n)]
    return list(range(n)), order


_TASK5 = [
    ([1, 2, 3, 4, 5, 8], [5, 1, 4, 2, 8, 3]),
    ([1, 1, 2, 3, 3, 3], [3, 1, 3, 2, 1, 3]),
    ([], []),
    ([7], [7]),
    (list(range(9)), list(range(8, -1, -1))),
    (list(range(10)), list(range(9, -1, -1))),
    ([0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [4, 3, 2, 1, 0, 0, 1, 2, 3, 4]),
]


def test_task5(fn):
    cases = list(_TASK5)
    expected, inputs = _permutation_case()
    cases.append((expected, inputs))
    return _run("Задача 5 (гибридная сортировка)", fn, cases)
