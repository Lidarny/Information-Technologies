def is_prime(n):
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
