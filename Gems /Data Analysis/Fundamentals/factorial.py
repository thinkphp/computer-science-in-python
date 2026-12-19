import math


def factorial_for(n):
    """Factorialul lui n, calculat cu o buclă for."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("n trebuie să fie un număr întreg nenegativ")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_while(n):
    """Factorialul lui n, calculat cu o buclă while."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("n trebuie să fie un număr întreg nenegativ")
    result = 1
    i = n
    while i > 1:
        result *= i
        i -= 1
    return result


for n in [0, 1, 5, 10, 15, 20]:
    f1, f2 = factorial_for(n), factorial_while(n)
    ok = (f1 == f2 == math.factorial(n))
    print(f"n = {n:2d} | for: {f1} | while: {f2} | identic: {ok}")
