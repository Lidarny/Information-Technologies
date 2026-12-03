def count_primes_up_to(n):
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
