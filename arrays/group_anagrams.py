"""Group Anagrams (LeetCode 49) — Day 4, Arrays & Hashing.

Problem
-------
Given an array of strings ``strs``, group the anagrams together. Two
strings are anagrams when they contain exactly the same letters with
the same frequencies, just possibly in a different order. The groups
and the strings inside each group may be returned in any order.

Examples
--------
>>> sorted(map(sorted, group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])))
[['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
>>> group_anagrams([""])
[['']]
>>> group_anagrams(["a"])
[['a']]

Approach
--------
Anagrams share one property: the count of each letter. So instead of
comparing every pair of strings, compute a signature for each string
once and use it as a hash-map key. The signature here is a tuple of
26 counts, one per lowercase letter (``count[ord(ch) - ord('a')]``).
Every string with the same signature is an anagram of the others in
its bucket, and strings with different signatures can never be
anagrams, so a single pass that appends each string to
``groups[signature]`` produces exactly the required grouping.

An alternative signature is the sorted string (``"".join(sorted(s))``),
which is simpler but costs O(k log k) per string of length k for the
sort. The counting signature costs O(k) per string, at the price of
assuming lowercase English letters, which the problem guarantees.

Complexity
----------
Time:  O(n * k) — n strings, each scanned once to build its count
       signature, where k is the length of the longest string.
       Building/hashing the 26-tuple is O(1) per string.
Space: O(n * k) — the output holds every input string once, plus one
       26-tuple key per distinct anagram group.
"""

from __future__ import annotations

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """Group strings that are anagrams of each other."""
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


if __name__ == "__main__":
    cases = [
        (["eat", "tea", "tan", "ate", "nat", "bat"],
         [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["abc", "bca", "cab", "xyz"], [["abc", "bca", "cab"], ["xyz"]]),
    ]

    def normalize(groups: list[list[str]]) -> list[list[str]]:
        return sorted(map(sorted, groups))

    for strs, expected in cases:
        result = group_anagrams(strs)
        print(f"group_anagrams({strs}) = {result} (expected groups {expected})")
        assert normalize(result) == normalize(expected)
    print("All examples passed.")
