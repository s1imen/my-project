from fib_utils import  is_fibonacci

def test_is_fibonacci_small_numbers():
    fib_numbers = [0, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    non_fib_numbers = [4, 6, 7, 9, 10, 11, 12, 14]

    for n in fib_numbers:
        assert is_fibonacci(n) is True, f"{n} должно быть числом Фибоначчи"

    for n in non_fib_numbers:
        assert is_fibonacci(n) is False, f"{n} не должно быть числом Фибоначчи"

def test_is_fibonacci_negative():
    assert is_fibonacci(-1) is False
    assert is_fibonacci(-5) is False

def test_is_fibonacci_large_fib():
    assert is_fibonacci(610) is True
    assert is_fibonacci(611) is False