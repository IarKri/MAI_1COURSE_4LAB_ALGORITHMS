from .errors import FibonacciRecursionNegativeValueError, InvalidType


def fibonacci_recursion(n):
    '''
    Функция подсчета n-ного члена последовательности Фибоначчи через рекурсию

    Attributes:
        n: порядковый номер в последовательности исходного члена

    Returns:
        n-ный член последовательности
    '''
    if type(n) != int:
        raise InvalidType

    if n < 0:
        raise FibonacciRecursionNegativeValueError

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci_recursion(n-1) + fibonacci_recursion(n-2)


def fibonacci_iteration(n):
    '''
    Функция подсчета n-ного члена последовательности Фибоначчи через итерации

    Attributes:
        n: порядковый номер в последовательности исходного члена

    Returns:
        n-ный член последовательности
    '''
    if n < 0:
        raise FibonacciRecursionNegativeValueError
    if type(n) != int:
        raise InvalidType

    a = 0
    b = 1

    for _ in range(n):
        a, b = b, a+b

    return a
