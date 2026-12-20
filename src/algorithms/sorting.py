from .errors import EmptyInputError, InvalidTypeToSortError


def bubble_sort(nums):

    if nums == None or nums == []:
        raise EmptyInputError

    try:
        for a in range(len(nums)-1):
            for b in range(0, len(nums) - a - 1):
                if nums[b] > nums[b+1]:
                    nums[b], nums[b+1] = nums[b+1], nums[b]
        return nums
    except TypeError:
        raise InvalidTypeToSortError


def merge_sort(nums):

    if nums == None or nums == []:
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
