"""Valid Anagram (LeetCode 242) — Day 2, Arrays & Hashing.

Problem
-------
Given two strings ``s`` and ``t``, return ``True`` if ``t`` is an
anagram of ``s``, and ``False`` otherwise. An anagram uses exactly the
same characters with the same frequencies, just possibly in a
different order.

Examples
--------
>>> is_anagram("anagram", "nagaram")
True
>>> is_anagram("rat", "car")
False
>>> is_anagram("aacc", "ccac")
False

Approach
--------
If the lengths differ, the strings cannot be anagrams, so return
``False`` immediately. Otherwise count the character frequencies of
``s`` in a hash map, then walk through ``t`` decrementing the count
for each character. If a character in ``t`` is missing from the map
or its remaining count is already zero, ``t`` uses that character more
times than ``s`` does, so it is not an anagram. Because the lengths
are equal, finishing the walk without a problem means every count has
reached exactly zero, so the strings are anagrams.

Why a hash map and not sorting? Sorting both strings also works
(O(n log n) time), but counting is a single linear pass over each
string with O(1) average hash-map operations. The trade-off is extra
memory for the counts, bounded by the number of distinct characters.

Complexity
----------
Time:  O(n) average — one pass over each string, where n is their
       common length; O(1) average map lookup/update per character.
Space: O(k) — k distinct characters in the map (at most 26 for
       lowercase English letters, so effectively O(1) in that case).
"""

from __future__ import annotations


def is_anagram(s: str, t: str) -> bool:
    """Return True if ``t`` is an anagram of ``s``."""
    if len(s) != len(t):
        return False

    counts: dict[str, int] = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1

    for char in t:
        remaining = counts.get(char, 0)
        if remaining == 0:
            return False
        counts[char] = remaining - 1

    return True


if __name__ == "__main__":
    cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("aacc", "ccac", False),
        ("", "", True),
        ("a", "a", True),
        ("ab", "a", False),
    ]
    for s, t, expected in cases:
        result = is_anagram(s, t)
        print(f"is_anagram({s!r}, {t!r}) = {result} (expected {expected})")
        assert result == expected
    print("All examples passed.")
