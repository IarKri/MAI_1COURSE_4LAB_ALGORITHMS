from src.algorithms.generators import generator_random


def test_generators_same_seed():

    size = 10

    first = generator_random(size)
    second = generator_random(size)

    assert first == second


def test_generators_different_seed():

    size = 10

    first = generator_random(size, seed=1)
    second = generator_random(size, seed=2)

    assert first != second
