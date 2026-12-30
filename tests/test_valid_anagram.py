from arrays.valid_anagram import is_anagram


def test_classic_anagram():
    assert is_anagram("anagram", "nagaram") is True


def test_not_anagram_same_length():
    assert is_anagram("rat", "car") is False


def test_same_letters_wrong_frequencies():
    assert is_anagram("aacc", "ccac") is False


def test_different_lengths():
    assert is_anagram("ab", "a") is False
    assert is_anagram("a", "ab") is False


def test_empty_strings():
    assert is_anagram("", "") is True


def test_single_character():
    assert is_anagram("a", "a") is True
    assert is_anagram("a", "b") is False


def test_repeated_characters():
    assert is_anagram("aaabbb", "bbbaaa") is True
    assert is_anagram("aaabbb", "aaaabb") is False


def test_character_not_in_first_string():
    assert is_anagram("abc", "abd") is False


def test_large_input_anagram():
    s = "abcd" * 2500
    t = "dcba" * 2500
    assert is_anagram(s, t) is True


def test_large_input_one_character_off():
    s = "a" * 9999 + "b"
    t = "a" * 10000
    assert is_anagram(s, t) is False
