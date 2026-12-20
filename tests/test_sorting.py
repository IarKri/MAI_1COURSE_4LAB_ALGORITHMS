import pytest


from src.algorithms.errors import EmptyInputError
from src.algorithms.sorting import bubble_sort, merge_sort


def test_empty_input_bubble_sort():

    input = None

    with pytest.raises(EmptyInputError):
        bubble_sort(input)


def test_empty_input_merge_sort():

    input = None

    with pytest.raises(EmptyInputError):
        merge_sort(input)


def test_empty_sequence_input_bubble_sort():

    input = []

    with pytest.raises(EmptyInputError):
        bubble_sort(input)


def test_empty_sequence_input_merge_sort():

    input = []

    with pytest.raises(EmptyInputError):
        merge_sort(input)


def test_one_element_input_bubble_sort():

    input = [1]

    assert bubble_sort(input) == [1]


def test_one_element_input_merge_sort():

    input = [1]

    assert merge_sort(input) == [1]


def test_sorted_array_bubble_sort():

    input = [1, 2, 3, 4, 5]

    assert bubble_sort(input) == [1, 2, 3, 4, 5]


def test_sorted_array_merge_sort():

    input = [1, 2, 3, 4, 5]

    assert merge_sort(input) == [1, 2, 3, 4, 5]


def test_reverse_sorted_array_bubble_sort():

    input = [5, 4, 3, 2, 1]

    assert bubble_sort(input) == [1, 2, 3, 4, 5]


def test_reverse_sorted_array_merge_sort():

    input = [5, 4, 3, 2, 1]

    assert merge_sort(input) == [1, 2, 3, 4, 5]


def test_duplicates_bubble_sort():

    input = [3, 2, 2, 5, 4, 4, 1]

    assert bubble_sort(input) == [1, 2, 2, 3, 4, 4, 5]


def test_duplicates_merge_sort():

    input = [3, 2, 2, 5, 4, 4, 1]

    assert merge_sort(input) == [1, 2, 2, 3, 4, 4, 5]


def test_negative_numbers_bubble_sort():

    input = [-3, -5, -8, 3, 0]

    assert bubble_sort(input) == [-8, -5, -3, 0, 3]


def test_negative_numbers_merge_sort():

    input = [-3, -5, -8, 3, 0]

    assert merge_sort(input) == [-8, -5, -3, 0, 3]
