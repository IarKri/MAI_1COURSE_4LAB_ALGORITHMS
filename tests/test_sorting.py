import pytest
import random

from src.algorithms.errors import EmptyInputError
from src.algorithms.sorting import bubble_sort, merge_sort


def test_empty_input_bubble_sort():

    data = None

    with pytest.raises(EmptyInputError):
        bubble_sort(data)


def test_empty_input_merge_sort():

    data = None

    with pytest.raises(EmptyInputError):
        merge_sort(data)


def test_empty_sequence_input_bubble_sort():

    data = []

    assert bubble_sort(data) == []


def test_empty_sequence_input_merge_sort():

    data = []

    assert merge_sort(data) == []


def test_one_element_input_bubble_sort():

    data = [1]

    assert bubble_sort(data) == [1]


def test_one_element_input_merge_sort():

    data = [1]

    assert merge_sort(data) == [1]


def test_sorted_array_bubble_sort():

    data = [1, 2, 3, 4, 5]

    assert bubble_sort(data) == [1, 2, 3, 4, 5]


def test_sorted_array_merge_sort():

    data = [1, 2, 3, 4, 5]

    assert merge_sort(data) == [1, 2, 3, 4, 5]


def test_reverse_sorted_array_bubble_sort():

    data = [5, 4, 3, 2, 1]

    assert bubble_sort(data) == [1, 2, 3, 4, 5]


def test_reverse_sorted_array_merge_sort():

    data = [5, 4, 3, 2, 1]

    assert merge_sort(data) == [1, 2, 3, 4, 5]


def test_duplicates_bubble_sort():

    data = [3, 2, 2, 5, 4, 4, 1]

    assert bubble_sort(data) == [1, 2, 2, 3, 4, 4, 5]


def test_duplicates_merge_sort():

    data = [3, 2, 2, 5, 4, 4, 1]

    assert merge_sort(data) == [1, 2, 2, 3, 4, 4, 5]


def test_negative_numbers_bubble_sort():

    data = [-3, -5, -8, 3, 0]

    assert bubble_sort(data) == [-8, -5, -3, 0, 3]


def test_negative_numbers_merge_sort():

    data = [-3, -5, -8, 3, 0]

    assert merge_sort(data) == [-8, -5, -3, 0, 3]


def test_bubble_sort():
    data = [1, 5, 8, 23, 5, 9, 0, -7, -8]

    assert bubble_sort(data) == sorted(data)


def test_merge_sort():
    data = [1, 5, 8, 23, 5, 9, 0, -7, -8]

    assert merge_sort(data) == sorted(data)


def test_original_list_changed_bubble_sort():
    data = [5, 2, 4, 1, 3]
    original = data.copy()

    bubble_sort(data)

    assert data != original


def test_original_list_changed_merge_sort():
    data = [5, 2, 4, 1, 3]
    original = data.copy()

    merge_sort(data)

    assert data == original


def test_huge_data_bubble_sort():

    data = [random.randint(-1000, 1000) for _ in range(1000)]
    expected = sorted(data)

    result = bubble_sort(data.copy())

    assert result == expected


def test_huge_data_merge_sort():

    data = [random.randint(-1000, 1000) for _ in range(1000)]
    expected = sorted(data)

    result = merge_sort(data.copy())

    assert result == expected
