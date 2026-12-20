class AlgorithmErrors(Exception):
    '''
    Родительский класс ошибок. Наследуется от Exception
    '''
    pass


class FibonacciRecursionNegativeValueError(AlgorithmErrors):
    '''
    Класс ошибки отрицательного значения номера элемента последовательности.

    Наследуется от AlgorithmErrors
    '''

    def __init__(self):
        super().__init__("Number of sequence cant be negative")


class InvalidType(AlgorithmErrors):
    '''
    Класс ошибки инвалидного типа данных.

    Наследуется от AlgorithmErrors
    '''

    def __init__(self):
        super().__init__("Invalid type of data")


class EmptyInputError(AlgorithmErrors):
    '''
    Класс ошибки пустого ввода на сортировку.

    Наследуется от AlgorithmErrors
    '''

    def __init__(self):
        super().__init__("Empty input")


class EmptyStackError(AlgorithmErrors):
    '''
    Класс ошибки пустого stack

    Наследуется от AlgorithmErrors
    '''

    def __init__(self):
        super().__init__("Empty stack")

