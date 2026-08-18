# 5. Wrong Return Statement
def sum_to_n_fixed(n):
    if n == 1:
        return 1
    return sum_to_n_fixed(n - 1) + n
