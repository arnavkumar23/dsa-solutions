"""Contains Duplicate (LeetCode 217) — Day 1, Arrays & Hashing.

Problem
-------
Given an integer array ``nums``, return ``True`` if any value appears at
least twice in the array, and ``False`` if every element is distinct.

Examples
--------
>>> contains_duplicate([1, 2, 3, 1])
True
>>> contains_duplicate([1, 2, 3, 4])
False
>>> contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2])
True

Approach
--------
Scan the array once, keeping every value seen so far in a hash set.
The first time the current value is already in the set, a duplicate
exists, so we can return ``True`` immediately without scanning the
rest. If the scan finishes without a repeat, all elements are distinct.

Why a set and not sorting? Sorting also works (O(n log n) time, O(1)
or O(n) extra space depending on the sort), but the set gives average
O(1) lookups, so the whole check is a single linear pass. The trade-off
is O(n) extra memory for the set.

Complexity
----------
Time:  O(n) average — one pass, O(1) average set lookup/insert.
Space: O(n) — in the worst case (all distinct) the set holds n values.
"""

from __future__ import annotations


def contains_duplicate(nums: list[int]) -> bool:
    """Return True if any value in ``nums`` appears at least twice."""
    seen: set[int] = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


if __name__ == "__main__":
    cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([], False),
        ([7], False),
    ]
    for nums, expected in cases:
        result = contains_duplicate(nums)
        print(f"contains_duplicate({nums}) = {result} (expected {expected})")
        assert result == expected
    print("All examples passed.")
