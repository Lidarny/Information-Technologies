def fibonacci(n):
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
