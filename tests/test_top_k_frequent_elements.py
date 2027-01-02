from arrays.top_k_frequent_elements import top_k_frequent


def test_classic_example():
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_single_element():
    assert top_k_frequent([1], 1) == [1]


def test_most_frequent_first():
    # Frequencies: 4 -> 4, 5 -> 2, 6 -> 1, so the order is forced.
    assert top_k_frequent([4, 4, 4, 4, 5, 5, 6], 2) == [4, 5]


def test_k_equals_distinct_count():
    # Asking for every distinct value returns all of them.
    assert sorted(top_k_frequent([1, 1, 2, 3, 3, 3], 3)) == [1, 2, 3]


def test_negative_numbers():
    # -2 occurs 3 times, -1 twice, 0 once.
    assert top_k_frequent([-1, -1, -2, -2, -2, 0], 1) == [-2]
    assert sorted(top_k_frequent([-1, -1, -2, -2, -2, 0], 2)) == [-2, -1]


def test_all_same_value():
    assert top_k_frequent([7, 7, 7, 7], 1) == [7]


def test_zero_k_returns_empty():
    assert top_k_frequent([1, 2, 2], 0) == []


def test_large_input():
    # Value v occurs v times for v in 1..100, so the top 3 are 100, 99, 98.
    nums = []
    for value in range(1, 101):
        nums.extend([value] * value)
    assert top_k_frequent(nums, 3) == [100, 99, 98]
