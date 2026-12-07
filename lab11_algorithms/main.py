import algorithms as alg

if __name__ == "__main__":
    assert alg.reverse_number(1337) == 7331
    assert alg.reverse_number(2160) == 612
    assert alg.gcd(100, 24) == 4
    assert alg.is_prime(19) is True
    assert alg.fibonacci(5) == 5
    assert alg.max_increasing_len([1, 3, 3, 7, 2, 9, 1000, 1001, 2]) == 4
    assert abs(alg.sqrt_newton(25, 1e-6) - 5.0) <= 1e-6
    assert alg.second_max([1337, 1667, 0, 19, 4]) == 1337
    assert alg.count_primes_up_to(11) == 5
    print("Все базовые проверки пройдены успешно!")
