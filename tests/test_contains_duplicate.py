from arrays.contains_duplicate import contains_duplicate


def test_duplicate_at_end():
    assert contains_duplicate([1, 2, 3, 1]) is True


def test_all_distinct():
    assert contains_duplicate([1, 2, 3, 4]) is False


def test_many_duplicates():
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True


def test_empty_array():
    assert contains_duplicate([]) is False


def test_single_element():
    assert contains_duplicate([7]) is False


def test_negative_numbers():
    assert contains_duplicate([-1, -2, -3, -1]) is True
    assert contains_duplicate([-1, -2, -3]) is False


def test_large_input_all_distinct():
    assert contains_duplicate(list(range(10_000))) is False


def test_large_input_duplicate_last():
    nums = list(range(10_000)) + [0]
    assert contains_duplicate(nums) is True
