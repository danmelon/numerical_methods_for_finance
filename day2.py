'''
## T1:

def sum_to_for(n):
    total = 0
    for i in range(1, n+1):
        total += i
    return total

def sum_to_while(n):
    i = 1
    total = 0
    while i <= n:
        total += i
        i += 1
    return total

for k in range(51):
    assert sum_to_for(k) == k*(k+1)//2
    assert sum_to_while(k) == k*(k + 1)//2

print("test passed")
print("sum_to_for(100):", sum_to_for(100))
print("sum_to_while(100)", sum_to_while(100))

'''
'''
## T2:

import math



def exp_series(x, tol = 1e-12):
    term = 1.0
    total = 1.0
    n = 0
    while abs(term) > tol:
        n += 1
        term *= x/n
        total += term

    return total, n

x = 1
print(exp_series(x))
print(math.exp(x))
'''
'''
## T3:

def newton_sqrt(a, tol = 1e-12):
    if a < 0:
        raise ValueError("Error: A must be non-negative")
    if a == 0:
        return 0.0, 0
    x = 1.0
    it = 0
    while abs(x * x -a) > tol:
        x = x = 0.5 * (x + a / x)
        it += 1
    return x, it

print(newton_sqrt(0.0001))
'''

## T4:

def bisect(f, lo, hi, tol=1e-12):
    if f(lo) * f(hi) > 0:
        raise ValueError("No sign change on interval")

    while hi - lo > tol:
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid

    return (lo + hi) / 2

root = bisect(lambda x: x**3 - x - 2, 1, 2)
print(f"Root = {root:.9f}")