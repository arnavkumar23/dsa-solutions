"""Two Sum (LeetCode 1) — Day 3, Arrays & Hashing.

Problem
-------
Given an array of integers ``nums`` and an integer ``target``, return
the indices of the two numbers that add up to ``target``. Exactly one
solution exists, and the same element may not be used twice. The answer
may be returned in any order.

Examples
--------
>>> two_sum([2, 7, 11, 15], 9)
[0, 1]
>>> two_sum([3, 2, 4], 6)
[1, 2]
>>> two_sum([3, 3], 6)
[0, 1]

Approach
--------
The brute-force check of every pair takes O(n^2) time. Instead, walk
the array once while remembering each value seen so far and its index
in a hash map. For the current value ``x`` at index ``i``, the only
partner that can complete the pair is ``target - x`` (the complement).
If that complement is already in the map, its stored index together
with ``i`` is the answer. Otherwise store ``x -> i`` and continue.

Checking before inserting matters: it guarantees an element is never
paired with itself. For ``[3, 3]`` with target 6, the first 3 is stored,
then the second 3 finds the first as its complement, giving ``[0, 1]``.
Because exactly one solution is guaranteed, the function always finds
the pair during the scan; the final ``raise`` is only a guard for
inputs that break that promise.

Complexity
----------
Time:  O(n) average — one pass, with O(1) average hash-map lookup and
       insert per element.
Space: O(n) — in the worst case the map holds every element before the
       matching partner appears.
"""

from __future__ import annotations


def two_sum(nums: list[int], target: int) -> list[int]:
    """Return indices of the two numbers in ``nums`` summing to ``target``."""
    seen: dict[int, int] = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index

    raise ValueError("no two numbers add up to the target")


if __name__ == "__main__":
    cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([-1, -2, -3, -4, -5], -8, [2, 4]),
        ([0, 4, 3, 0], 0, [0, 3]),
    ]
    for nums, target, expected in cases:
        result = two_sum(nums, target)
        print(f"two_sum({nums}, {target}) = {result} (expected {expected})")
        assert result == expected
    print("All examples passed.")
