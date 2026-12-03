def reverse_number(n):
    n = list(str(n))
    res = ''
    for i in range(len(n)):
        res = str(res) + n[i]
    return int(res[::-1])

print(reverse_number(1337))

def reverse_number_1(n):
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10
    else:
        return rev

print(reverse_number_1(1337))
