
from src.matcher.data_gen import generate_data


def test_data_counts():
    data = generate_data(seed=42)

    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["outcomes"]) == 1200


def test_reproducibility():
    first_run = generate_data(seed=42)
    second_run = generate_data(seed=42)

    assert first_run == second_run


def test_different_seeds():
    first_run = generate_data(seed=42)
    second_run = generate_data(seed=100)

    assert first_run != second_run
