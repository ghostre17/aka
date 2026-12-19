import sys

sys.setrecursionlimit(20000)


def iteratif_naif(base, n):
    hasil = 1
    for i in range(n):
        hasil *= base
    return hasil


def iteratif_cepat(base, n):
    hasil = 1
    while n > 0:
        if n % 2 == 1:
            hasil *= base
        base *= base
        n //= 2
    return hasil


def rekursif_naif(base, n):
    if n == 0:
        return 1
    return base * rekursif_naif(base, n - 1)


def rekursif_cepat(base, n):
    if n == 0:
        return 1
    half = rekursif_cepat(base, n // 2)
    return half * half if n % 2 == 0 else half * half * base


def linear_count(n):
    return n


def fast_count(n):
    count = 0
    while n > 0:
        count += 1 if n % 2 == 0 else 2
        n //= 2
    return count