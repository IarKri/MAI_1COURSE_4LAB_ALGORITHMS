import pytest


from src.algorithms.errors import EmptyStackError
from src.algorithms.stack import Stack


def test_empty_stack_error_peek():

    stack = Stack()

    with pytest.raises(EmptyStackError):
        stack.peek()


def test_empty_stack_error_pop():

    stack = Stack()

    with pytest.raises(EmptyStackError):
        stack.pop()


def test_push_stack():
    stack = Stack()

    stack.push(5)

    assert len(stack) == 1


def test_peek_stack():
    stack = Stack()

    stack.push(5)

    assert stack.peek() == 5


def test_len_stack():
    stack = Stack()

    stack.push(5)
    stack.push(6)

    assert len(stack) == 2


def test_pop_stack():
    stack = Stack()

    stack.push(5)

    assert stack.pop() == 5
    assert len(stack) == 0


def test_bool_stack():
    stack = Stack()

    assert len(stack) == bool(stack)
