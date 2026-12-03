def gcd(a, b):
    while b != 0:
        temp = b
        b = a % b
        a = temp
    else:
        return a

print(gcd(10, 65))
