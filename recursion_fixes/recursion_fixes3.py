# 3. No Progress Towards Base Case
def countdown_fixed(n):
    if n == 0:
        return
    print(n)
    countdown_fixed(n - 1) # Oluline: vähendame n väärtust
