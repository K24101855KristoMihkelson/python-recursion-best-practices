# 2. Incorrect Base Case (Handling n=0)
def factorial_fixed_v2(n):
    if n == 0: return 1
    return n * factorial_fixed_v2(n - 1)
