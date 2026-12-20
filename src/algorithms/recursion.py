from .errors import FibonacciRecursionNegativeValueError


def fibonacci_recursion(n):

    if n < 0:
        raise FibonacciRecursionNegativeValueError

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci_recursion(n-1) + fibonacci_recursion(n-2)


def fibonacci_iteration(n):

    if n < 0:
        raise FibonacciRecursionNegativeValueError

    a = 0
    b = 1

    for iteration_number in range(n):
        a, b = b, a+b

    return a
