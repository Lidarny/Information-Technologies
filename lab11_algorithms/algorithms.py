def reverse_number(n):
    """
    принимает неотрицательное целое число n и возвращает новое целое число, полученное записью цифр исходного числа в обратном порядке
    """
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10
    else:
        return rev

def gcd(a, b):
    """
    Вычисляет наибольший общий делитель (НОД) двух целых неотрицательных чисел
    """
    while b != 0:
        temp = b
        b = a % b
        a = temp
    else:
        return a

def is_prime(n):
    """
    Функция определяет, является ли целое число n простым (имеет ровно два натуральных делителя: 1 и само себя)
    """
    if n <= 1:
        return False
    d = 2
    while d*d <= n:
        if n % d == 0:
            return False
        else:
            d = d + 1
    else:
        return True

def fibonacci(n):
    """
    Вычисляет n-е число Фибоначчи для целого n >= 0, где последовательность начинается с 0, 1, 1, 2, 3, 5, 8...
    """
    if n == 0:
        return 0
    else:
        prev = 0
        curr = 1
        i = 1
        while i < n:
            nxt = prev + curr
            prev = curr
            curr = nxt
            i = i + 1
        else:
            return curr

def max_increasing_len(arr):
    """
    Находит максимальную длину непрерывного строго возрастающего подотрезка
    """
    if len(arr) == 0:
        return 0
    else:
        cur = 1
        best = 1
        i = 1
        while i < len(arr):
            while i < len(arr) and arr[i] > arr[i-1]:
                cur = cur + 1
                best = max(best, cur)
                i = i + 1
            else:
                cur = 1
                best = max(best, cur)
                i = i + 1
        else:
            return best

def sqrt_newton(n, eps=1e-6):
    """
    Приближённо вычисляет квадратный корень из неотрицательного числа n с заданной точностью eps
    """
    if n == 0:
        return 0.0
    else:
        x = n / 2
        while abs(x*x - n) > eps:
            x = 0.5 * (x + n / x)
        else:
            return x

def second_max(arr):
    """
    Возвращает второй по величине элемент среди различных значений списка
    """
    if len(arr) < 2:
        return None
    else:
        m1 = float('-inf')
        m2 = float('-inf')
        i = 0
        while i < len(arr):
            if arr[i] > m1:
                m2 = m1
                m1 = arr[i]
            else:
                if m2 < arr[i] and arr[i] < m1:
                    m2 = arr[i]
            i = i + 1
        else:
            return m2

def count_primes_up_to(n):
    """
    Подсчитывает, сколько простых чисел содержится в диапазоне от 2 до целого числа n включительно
    """
    cnt = 0
    num = 2
    while num <= n:
        is_p = True
        d = 2
        while d * d <= num and is_p:
            if num % d == 0:
                is_p = False
                d = d + 1
            else:
                d = d + 1
        else:
            if is_p:
                cnt = cnt + 1
                num = num + 1
            else:
                num = num + 1
    else:
        return cnt