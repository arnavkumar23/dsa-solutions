import pytest

from arrays.two_sum import two_sum


def test_classic_example():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_solution_not_at_start():
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_duplicate_values():
    assert two_sum([3, 3], 6) == [0, 1]


def test_negative_numbers():
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]


def test_zero_target_with_zeros():
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]


def test_element_not_paired_with_itself():
    # 3 + 3 would make 6, but there is only one 3; the pair is 3 + 3
    # only when a second 3 exists, so here 2 + 4 is the answer.
    assert two_sum([3, 2, 4], 6) == [1, 2]
    with pytest.raises(ValueError):
        two_sum([3], 6)


def test_no_solution_raises():
    with pytest.raises(ValueError):
        two_sum([1, 2, 3], 100)


def test_large_input():
    nums = list(range(10000)) + [20000]
    # 0 + 20000 is not present as a pair until the last element:
    # complement of 20000 is 0, stored at index 0.
    assert two_sum(nums, 20000) == [0, 10000]
