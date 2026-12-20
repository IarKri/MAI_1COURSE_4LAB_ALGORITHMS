from .errors import EmptyInputError, InvalidTypeToSortError


def bubble_sort(nums):
    '''
    Функция сортировки последовательности пузырьком

    Attributes:
        nums: последовательность для сортировки

    Returns:
        nums: отсортированная исходная последовательность

    Raises:
        EmptyInputError: пустой ввод

        InvalidTypeToSortError: некорректный ввод
    '''
    if nums in (None, []):
        raise EmptyInputError

    try:
        for a in range(len(nums)-1):
            for b in range(len(nums) - a - 1):
                if nums[b] > nums[b+1]:
                    nums[b], nums[b+1] = nums[b+1], nums[b]
        return nums
    except TypeError:
        raise InvalidTypeToSortError


def merge_sort(nums):
    '''
    Функция сортировки последовательности слиянием подпоследовательностей

    Attributes:
        nums: последовательность для сортировки

    Returns: отсортированная исходная последовательность

    Raises:
        EmptyInputError: пустой ввод

        InvalidTypeToSortError: некорректный ввод
    '''
    if nums in (None, []):
        raise EmptyInputError

    try:
        if len(nums) <= 1:
            return nums

        middle = len(nums) // 2

        left_part = merge_sort(nums[:middle])
        right_part = merge_sort(nums[middle:])

        return merge(left_part, right_part)
    except TypeError:
        raise InvalidTypeToSortError


def merge(left_part, right_part):
    '''
    Вспомогательная функция для реализации функции сортировки слиянием

    Attributes:
        left_part: левая часть последовательности

        right_part: правая часть последовательности

    Returns:
        result: слитые в упорядоченном порядке правая и левая части

    '''
    result = []
    a = 0
    b = 0

    while a < len(left_part) and b < len(right_part):
        if left_part[a] <= right_part[b]:
            result.append(left_part[a])
            a += 1
        else:
            result.append(right_part[b])
            b += 1
    result.extend(left_part[a:])
    result.extend(right_part[b:])

    return result
