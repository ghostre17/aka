import numpy as np

def linear_count(n):
    count = 0
    
    for i in range(n):
        count += 1
        
    return count

def fast_count(n):
    count = 0

    while n > 0:
        count += 1 if n % 2 == 0 else 2
        n //= 2

    return count

def naive_power(base, exp):
    if exp == 0:
        return 1

    return base * naive_power(base, exp - 1)

def fast_power(basis, n):
    
    if n == 0:
        return 1
    
    half = fast_power(basis, n // 2)
    
    return half * half if n % 2 == 0 else half * half * basis
