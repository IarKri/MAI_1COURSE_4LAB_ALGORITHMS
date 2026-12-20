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


class InvalidTypeToSortError(AlgorithmErrors):
    '''
    Класс ошибки инвалидного типа данных для сортировки.

    Наследуется от AlgorithmErrors
    '''

    def __init__(self):
        super().__init__("Such type of data cant be sorted")


class EmptyInputError(AlgorithmErrors):
    '''
    Класс ошибки пустого ввода на сортировку.

    Наследуется от AlgorithmErrors
    '''

    def __init__(self):
        super().__init__("Empty input")
