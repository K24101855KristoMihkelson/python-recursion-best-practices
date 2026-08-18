# 4. Too Many Recursive Calls (Memoization)
def fib_optimized(n, memo={}):
    if n in memo: return memo[n]
    if n <= 1: return n
    memo[n] = fib_optimized(n - 1, memo) + fib_optimized(n - 2, memo)
    return memo[n]
