from .errors import EmptyStackError


class Stack:
    '''
    Стэк на основе списка

    Хранит в себе значения

    Attributes:
        items: список, для хранения элементов
    '''

    def __init__(self):
        '''
        создание пустого списка, в котором будут лежать элементы
        '''
        self.items = []

    def push(self, item):
        '''
        Добавление элемента в стэк

        Args:
            item: элемент, добавляемый в стэк
        '''
        self.items.append(item)

    def pop(self):
        '''
        Удаление верхнего элемента из стэка с выводом

        Returns: последний элемент стэка

        Raises:
            EmptyStackError: Ошибка пустого стэка, если стэк пуст
        '''
        if self.items:
            return self.items.pop()
        else:
            raise EmptyStackError

    def peek(self):
        '''
        Вывод последнего элемента стэка

        Returns: последний элемент стэка

        Raises:
            EmptyStackError: Ошибка пустого стэка, если стэк пуст
        '''
        if self.items:
            return self.items[-1]
        else:
            raise EmptyStackError

    def __len__(self):
        '''
        Длина стэка
        '''
        return len(self.items)

    def __bool__(self):
        '''
        Проверка стэка на пустоту
        '''
        return bool(self.items)
