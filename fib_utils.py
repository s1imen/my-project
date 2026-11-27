import math

def is_perfect_square(x: int) -> bool:
    s = int(math.isqrt(x))
    return s * s == x

def is_fibonacci(n: int) -> bool:
    if n < 0:
        return False
    return is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4)