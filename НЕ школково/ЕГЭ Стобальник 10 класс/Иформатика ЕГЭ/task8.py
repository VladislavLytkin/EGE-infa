import sys
sys.setrecursionlimit(10**8)

def g(n):
    if n <= 10:
        return n
    else:
        return g(n - 2) + 1

def f(n):
    return g(n) + g(n - 1)

print(f(26728))