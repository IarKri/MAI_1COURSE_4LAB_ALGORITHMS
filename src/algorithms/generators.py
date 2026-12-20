import random


from .constants import (
    NEARLY_SORTED_STEP,
    RANDOM_DUPLICATES_MAX,
    RANDOM_DUPLICATES_MIN,
    RANDOM_MAX,
    RANDOM_MIN,
    RANDOM_SEED
)
from .sorting import bubble_sort


def generator_random(size, seed=RANDOM_SEED):
    '''
    Генератор случайных чисел

    Returns: последовательность случайных чисел
    '''

    random.seed(seed)
    return [random.randint(RANDOM_MIN, RANDOM_MAX) for i in range(size)]


def generator_sorted_random(size, seed=RANDOM_SEED):
    '''
    Генератор упоряоченных случайных чисел

    Returns: упорядоченная последовательность случайных чисел
    '''

    random.seed(seed)
    nums = [random.randint(RANDOM_MIN, RANDOM_MAX) for i in range(size)]
    return bubble_sort(nums)


def generator_sorted_in_reverse_random(size, seed=RANDOM_SEED):
    '''
    Генератор упорядоченных в обратном порядке случайных чисел

    Returns: последовательность упорядоченных в обратном порядке случайных чисел
    '''

    random.seed(seed)
    nums = bubble_sort([random.randint(RANDOM_MIN, RANDOM_MAX)
                       for i in range(size)])
    return nums[::-1]


def generator_many_duplicates_random(size, seed=RANDOM_SEED):
    '''
    Генератор случайных чисел с большим количеством дупликатов

    Returns: последовательность случайных чисел с большим количеством дупликатов
    '''

    random.seed(seed)
    return [random.randint(RANDOM_DUPLICATES_MIN, RANDOM_DUPLICATES_MAX) for i in range(size)]


def generator_close_to_sorted_random(size, seed=RANDOM_SEED):
    '''
    Генератор почти упоряоченных случайных чисел

    Returns: последовательность почти упорядоченных случайных чисел
    '''

    random.seed(seed)
    nums = bubble_sort([random.randint(RANDOM_MIN, RANDOM_MAX)
                       for i in range(size)])

    for i in range(0, len(nums) - 1, NEARLY_SORTED_STEP):
        nums[i], nums[i+1] = nums[i+1], nums[i]

    return nums
