"""Локальные тесты семинара 4.

Положите этот файл рядом с ноутбуком и выполните в ноутбуке:

    from lab04_tests import test_task1, test_task2, test_task3, test_task4, test_task5

Задачи:

1. ``HashTable`` — таблица с цепочками (класс);
2. ``MinHeap`` — двоичная куча (класс);
3. ``task3(a)`` — самое частое значение;
4. ``task4(a, k)`` — пара с суммой;
5. ``task5(a, k)`` — k наименьших.

Классы проверяются так:

    test_task1(HashTable)
    test_task2(MinHeap)

Функции получают данные параметрами и возвращают ответ через ``return``:

    def task3(a):
        ...
        return ...

    test_task3(task3)

Тест вызывает решение на наборе аргументов и сравнивает возвращённое
значение с ожидаемым. Если решение не пройдено, тест показывает вызов,
ожидаемый ответ и то, что вернула функция. В задаче 4 принимается любая
верная пара индексов. В файле нет решений: только аргументы, проверки
и ожидаемые результаты.
"""

from __future__ import annotations

import copy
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


def _run_class(title, trial, trials=3):
    """Проверить класс на нескольких прогонах; trial(seed) -> (ok, message)."""
    for number in range(1, trials + 1):
        seed = number - 1
        try:
            ok, message = _invoke(trial, (seed,))
        except _Timeout:
            print(f"{title}: не пройдено на тесте {number} из {trials}")
            print(f"  решение не уложилось в {TIMEOUT} секунд")
            return False
        except Exception:
            print(f"{title}: не пройдено на тесте {number} из {trials}")
            print(f"  решение упало с ошибкой:\n{traceback.format_exc(limit=2)}")
            return False
        if not ok:
            print(f"{title}: не пройдено на тесте {number} из {trials}")
            print(f"  {message}")
            return False
    print(f"{title}: пройдено {trials} из {trials}")
    return True


# --- задача 1: хеш-таблица с цепочками --------------------------------------

_MISSING = object()


def _hash_table_trial(HashTable, seed):
    rng = random.Random(seed)
    t = HashTable(4)                 # малая ёмкость — проверим рост
    model = {}
    for step in range(100):
        key = rng.randint(0, 12)
        action = rng.randrange(4)
        if action == 0:
            value = rng.randint(-100, 100)
            t.put(key, value)
            model[key] = value
        elif action == 1:
            got = t.get(key, _MISSING)
            expected = model.get(key, _MISSING)
            if expected is _MISSING:
                if got is not _MISSING:
                    return False, f"get({key}, default): получили {got!r}, ждали default"
            elif got != expected:
                return False, f"get({key}): получили {got!r}, ждали {expected!r}"
        elif action == 2:
            got = t.contains(key)
            expected = key in model
            if got != expected:
                return False, f"contains({key}): получили {got!r}, ждали {expected!r}"
        else:
            got = t.remove(key)
            expected = key in model
            if got != expected:
                return False, f"remove({key}): получили {got!r}, ждали {expected!r}"
            if expected:
                del model[key]

        if len(t) != len(model):
            return False, f"len: получили {len(t)}, ждали {len(model)} после шага {step}"
        for k, v in model.items():
            if t.get(k) != v:
                return False, f"get({k}): получили {t.get(k)!r}, ждали {v!r}"
    return True, ""


def test_task1(HashTable):
    return _run_class(
        "Задача 1 (хеш-таблица с цепочками)",
        lambda seed: _hash_table_trial(HashTable, seed),
    )


# --- задача 2: двоичная куча -------------------------------------------------

def _heap_trial(MinHeap, seed):
    rng = random.Random(seed)

    items = [rng.randint(-100, 100) for _ in range(40)]
    h = MinHeap(items)
    expected = sorted(items)
    for number, want in enumerate(expected, start=1):
        got = h.pop_min()
        if got != want:
            return False, (
                f"конструктор из списка: на {number}-м извлечении "
                f" получили {got!r}, ждали {want!r}"
            )
    if len(h) != 0:
        return False, f"len после извлечения всех элементов: {len(h)}"

    h = MinHeap()
    model = []
    for step in range(150):
        if not model or rng.random() < 0.55:
            value = rng.randint(-100, 100)
            h.push(value)
            model.append(value)
        else:
            want = min(model)
            got = h.pop_min()
            if got != want:
                return False, f"pop_min(): получили {got!r}, ждали {want!r}"
            model.remove(want)

        if len(h) != len(model):
            return False, f"len: получили {len(h)}, ждали {len(model)} после шага {step}"
        if model and h.peek_min() != min(model):
            return False, f"peek_min(): получили {h.peek_min()!r}, ждали {min(model)!r}"

    while model:
        want = min(model)
        got = h.pop_min()
        if got != want:
            return False, f"pop_min(): получили {got!r}, ждали {want!r}"
        model.remove(want)

    for method in ("peek_min", "pop_min"):
        try:
            getattr(h, method)()
        except IndexError:
            pass
        else:
            return False, f"{method}() на пустой куче не поднял IndexError"
    return True, ""


def test_task2(MinHeap):
    return _run_class(
        "Задача 2 (двоичная куча)",
        lambda seed: _heap_trial(MinHeap, seed),
    )


# --- задача 3: самое частое значение ----------------------------------------

def _big_frequency_case():
    n = 200000
    values = [i % 1000 for i in range(n)]     # все значения по 200 раз
    return 0, values                          # при равенстве — меньшее


_TASK3 = [
    (3, [3, 1, 3, 2, 1, 3]),
    (7, [7]),
    (4, [5, 5, 4, 4]),
    (-1, [-1, 2, -1, 2, 2, -1, 3]),
    _big_frequency_case(),
]


def test_task3(fn):
    return _run("Задача 3 (самое частое значение)", fn, _TASK3)


# --- задача 4: пара с суммой -------------------------------------------------

def _big_pair_case():
    n = 200000
    values = list(range(n))
    target = values[-2] + values[-1]
    return (n - 1, n), values, target


_TASK4 = [
    ((1, 4), [-3, 1, 2, 4, 5], 1),
    ((1, 2), [2, 7, 11, 15], 9),
    ((4, 5), [1, 2, 3, 4, 4, 9], 8),
    ((1, 2), [2, 3], 5),
    _big_pair_case(),
]


def _check_pair(args, got):
    """Проверить пару индексов для задачи 4."""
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


def test_task4(fn):
    return _run(
        "Задача 4 (пара с суммой)",
        fn,
        _TASK4,
        check=_check_pair,
        expectation="любую верную пару i < j с нужной суммой",
    )


# --- задача 5: k наименьших -------------------------------------------------

def _big_smallest_case():
    n = 200000
    k = 100
    values = [(i * 7919) % n for i in range(n)]    # перестановка 0..n-1
    return list(range(k)), values, k


_TASK5 = [
    ([1, 2, 4], [5, 1, 4, 2, 8], 3),
    ([1, 2, 3], [3, 2, 1], 3),
    ([7], [7], 1),
    ([-5, -5], [-1, -5, 0, 3, -5, 2], 2),
    _big_smallest_case(),
]


def test_task5(fn):
    return _run("Задача 5 (k наименьших)", fn, _TASK5)
