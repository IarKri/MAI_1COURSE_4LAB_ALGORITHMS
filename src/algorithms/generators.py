import random


from .sorting import bubble_sort
from .constants import (
    RANDOM_SEED,
    RANDOM_MIN,
    RANDOM_MAX,
    RANDOM_DUPLICATES_MIN,
    RANDOM_DUPLICATES_MAX,
    NEARLY_SORTED_STEP
)


def generator_random(size):

    random.seed(RANDOM_SEED)
    return [random.randint(RANDOM_MIN, RANDOM_MAX) for i in range(size)]


def generator_sorted_random(size):

    random.seed(RANDOM_SEED)
    nums = [random.randint(RANDOM_MIN, RANDOM_MAX) for i in range(size)]
    return (bubble_sort(nums))


def generator_sorted_in_reverse_random(size):

    random.seed(RANDOM_SEED)
    nums = bubble_sort([random.randint(RANDOM_MIN, RANDOM_MAX)
                       for i in range(size)])
    return nums[::-1]


def generator_many_duplicates_random(size):

    random.seed(RANDOM_SEED)
    return [random.randint(RANDOM_DUPLICATES_MIN, RANDOM_DUPLICATES_MAX) for i in range(size)]


def generator_close_to_sorted_random(size):

    random.seed(RANDOM_SEED)
    nums = bubble_sort([random.randint(RANDOM_MIN, RANDOM_MAX)
                       for i in range(size)])

    for i in range(0, len(nums) - 1, NEARLY_SORTED_STEP):
        nums[i], nums[i+1] = nums[i+1], nums[i]

    return nums
