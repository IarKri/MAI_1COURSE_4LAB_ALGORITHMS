import time
import csv
import statistics

from .sorting import bubble_sort, merge_sort
from .generators import (
    generator_random,
    generator_sorted_random,
    generator_sorted_in_reverse_random,
    generator_many_duplicates_random,
    generator_close_to_sorted_random
)
from .constants import (
    BENCHMARK_SIZES,
    BENCHMARK_REPS,
    BENCHMARK_OUTPUT_FILE,
    CSV_COLUMNS
)


def benchmark(sort_function, data, reps=BENCHMARK_REPS):
    measurements = []

    for i in range(reps):
        test_data = data.copy()

        start = time.perf_counter()
        sort_function(test_data)
        end = time.perf_counter()

        measurements.append(end - start)

    return statistics.mean(measurements)


def run_benchmark():
    algorithms = {
        "Bubble sort": bubble_sort,
        "Merge sort": merge_sort
    }

    generators = {
        "Random": generator_random,
        "Sorted": generator_sorted_random,
        "Reversed sorted": generator_sorted_in_reverse_random,
        "Duplicates": generator_many_duplicates_random,
        "Close to sorted": generator_close_to_sorted_random
    }

    reps = BENCHMARK_REPS

    sizes = BENCHMARK_SIZES

    results = []

    for size in sizes:
        for generator_type, generator in generators.items():
            data = generator(size)

            for algorithm_type, algorithm in algorithms.items():

                spent_time = benchmark(
                    algorithm,
                    data,
                    reps
                )

                results.append({
                    "Algorithm": algorithm_type,
                    "Generator": generator_type,
                    "Size": len(data),
                    "Reps": reps,
                    "Spent time in average (sec)": spent_time
                })

    with open(
        BENCHMARK_OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=BENCHMARK_OUTPUT_FILE)
        writer.writeheader()
        writer.writerows(results)
