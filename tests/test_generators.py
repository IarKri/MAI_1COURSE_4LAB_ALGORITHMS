from src.algorithms.generators import generator_random


def test_generators_seed():

    size = 10

    first = generator_random(size)
    second = generator_random(size)

    assert first == second
