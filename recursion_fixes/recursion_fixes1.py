# 1. Missing Base Case
def factorial_fixed(n):
    if n == 0: return 1
    return n * factorial_fixed(n - 1)
