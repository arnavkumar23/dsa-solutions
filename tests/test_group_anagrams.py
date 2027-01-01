from arrays.group_anagrams import group_anagrams


def normalize(groups):
    """Order-insensitive comparison: sort each group, then sort groups."""
    return sorted(map(sorted, groups))


def test_classic_example():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert normalize(result) == normalize(
        [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    )


def test_empty_string():
    assert group_anagrams([""]) == [[""]]


def test_single_character():
    assert group_anagrams(["a"]) == [["a"]]


def test_all_anagrams_one_group():
    result = group_anagrams(["abc", "bca", "cab", "acb"])
    assert normalize(result) == [["abc", "acb", "bca", "cab"]]


def test_no_anagrams_each_alone():
    result = group_anagrams(["abc", "def", "ghi"])
    assert normalize(result) == [["abc"], ["def"], ["ghi"]]


def test_same_letters_different_counts_not_grouped():
    # "aab" and "abb" use the same letters but with different
    # frequencies, so they are not anagrams.
    result = group_anagrams(["aab", "aba", "abb", "bab"])
    assert normalize(result) == normalize([["aab", "aba"], ["abb", "bab"]])


def test_duplicate_strings_stay_together():
    result = group_anagrams(["tea", "tea", "eat"])
    assert normalize(result) == [["eat", "tea", "tea"]]


def test_empty_input():
    assert group_anagrams([]) == []


def test_large_input():
    # 1000 copies each of two anagram families plus one odd word out.
    strs = ["listen", "silent", "enlist"] * 1000 + ["hello"]
    result = group_anagrams(strs)
    assert len(result) == 2
    sizes = sorted(len(group) for group in result)
    assert sizes == [1, 3000]
