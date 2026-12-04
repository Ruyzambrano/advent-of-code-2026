from pytest import fixture

from day_2.main import get_unique_ids, get_counts, multiply_most_ids, multiply_least_ids

@fixture
def fake_list():
    return [
        "57",
        "57",
        "55",
        "57",
        "76",
        "78",
        "57",
        "45",
        "43",
        "78",
        "43",
        "76",
        "43",
        "78",
        "57",
        "45",
        "57",
        "76",
        "43",
        "43",
        "76"
        ]

@fixture
def target_dict():
    return [
        {"id": 57, "counts": 6},
        {"id": 43, "counts": 5},
        {"id": 76, "counts": 4},
        {"id": 78, "counts": 3},
        {"id": 45, "counts": 2},
        {"id": 55, "counts": 1}
    ]


@fixture
def unique_ids():
    return[
        "57",
        "55",
        "76",
        "78",
        "45",
        "43"
        ]

def test_get_unique_ids(fake_list, unique_ids):
    assert sorted(get_unique_ids(fake_list)) == sorted(unique_ids)

def test_get_counts(fake_list, target_dict):
    assert get_counts(fake_list) == target_dict

def test_multiply_most_ids(target_dict):
    assert multiply_most_ids(target_dict) == 186276

def test_multipyl_least_ids(target_dict):
    assert multiply_least_ids(target_dict) == 193050