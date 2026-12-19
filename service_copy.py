import numpy as np

def linear_count(n):
    count = 0
    
    for i in range(n):
        count += 1
        
    return count

def fast_count(n):
    if n == 0:
        return 0
    
    half_count = fast_count(n // 2)
    
    if n % 2 == 0:
        return half_count + 1
    
    return half_count + 2

def naive_power(base, exp):
    result = 1

    for _ in range(exp):
        result *= base

    return result

def fast_power(basis, n):
    
    if n == 0:
        return 1
    
    half = fast_power(basis, n // 2)
    
    return half * half if n % 2 == 0 else half * half * basis
