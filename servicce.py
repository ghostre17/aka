import numpy as np

def linear(n):
    count = 0
    
    for i in range(n):
        count += 1
        
    return count

def logn(n):
    count = 0
    
    while n > 1:
        n //= 2
        count += 1
        
    return count

def naive_power(base, exp):
    result = 1

    for i in range(exp):
        result *= base

    return result

def fast_power(basis, n):
    result = 1
    
    while n > 0:
        if n % 2 == 1:
            result *= basis
            
        basis *= basis
        n //= 2
    
    return result

def count_mults_fast(n):
    count = 0
    while n > 0:
        if n & 1:
            count += 1
        count += 1
        n >>= 1
    return count


def estimate_growth(counts):
    y = np.asarray(counts, dtype=float)
    x = np.arange(len(y))
    
    slope, intercept = np.polyfit(x, np.log(y), 1)
    r = np.exp(slope) - 1
    
    fitted_last = np.exp(intercept + slope * (len(y) - 1))
    return r, fitted_last

def forecast(initial, growth_rate, periods):    
    growth_factor = 1 + growth_rate
    
    prediction = initial * fast_power(growth_factor, periods)
    
    return round(prediction)

def mape(actual, predicted):
    a, p = np.asarray(actual, float), np.asarray(predicted, float)
    return np.mean(np.abs((a - p)/ a)) * 100