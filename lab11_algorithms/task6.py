def sqrt_newton(n, eps=1e-6):
    if n == 0:
        return 0.0
    else:
        x = n / 2
        while abs(x*x - n) > eps:
            x = 0.5 * (x + n / x)
        else:
            return x
