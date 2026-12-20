class AlgorithmErrors(Exception):
    pass


class FibonacciRecursionNegativeValueError(AlgorithmErrors):
    def __init__(self):
        super().__init__("Number of sequence cant be negative")


class InvalidTypeToSortError(AlgorithmErrors):
    def __init__(self):
        super().__init__("Such type of data cant be sorted")


class EmptyInputError(AlgorithmErrors):
    def __init__(self):
        super().__init__("Empty input")
