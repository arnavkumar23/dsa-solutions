"""Top K Frequent Elements (LeetCode 347) — Day 5, Arrays & Hashing.

Problem
-------
Given an integer array ``nums`` and an integer ``k``, return the ``k``
most frequent elements. The answer may be returned in any order, and
the test data guarantees the answer is unique (no tie at the cut-off).

Examples
--------
>>> top_k_frequent([1, 1, 1, 2, 2, 3], 2)
[1, 2]
>>> top_k_frequent([1], 1)
[1]

Approach
--------
First count how often each value occurs with a hash map. The key
observation for the second step is that a frequency can never exceed
``len(nums)``, so frequencies live in a small known range: 1..n.
That makes bucket sort natural — create ``n + 1`` buckets where bucket
``f`` holds every value that occurs exactly ``f`` times, then walk the
buckets from the highest frequency downwards, collecting values until
``k`` of them have been taken.

This beats the two obvious alternatives:

* Sorting the distinct values by frequency costs O(m log m) for ``m``
  distinct values.
* A min-heap of size ``k`` costs O(m log k), which is better than a
  full sort when ``k`` is small, but still logarithmic per element.

Bucket sort avoids comparisons altogether because the frequency range
is bounded by ``n``, giving a strictly linear solution. Within one
bucket, values keep the order in which they were first seen, which is
fine since any order is accepted.

Complexity
----------
Time:  O(n) — one pass to count, one pass to fill the buckets, and one
       scan over at most ``n + 1`` buckets to collect the answer.
Space: O(n) — the frequency map plus the buckets together hold each
       distinct value once, and there are ``n + 1`` bucket slots.
"""

from __future__ import annotations

from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """Return the ``k`` most frequent values in ``nums``."""
    if k <= 0:
        return []

    frequencies = Counter(nums)

    # buckets[f] = values occurring exactly f times. Index 0 stays
    # empty because a value in the map occurs at least once.
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for value, frequency in frequencies.items():
        buckets[frequency].append(value)

    result: list[int] = []
    for frequency in range(len(nums), 0, -1):
        for value in buckets[frequency]:
            result.append(value)
            if len(result) == k:
                return result
    return result


if __name__ == "__main__":
    cases = [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([4, 4, 4, 4, 5, 5, 6], 2, [4, 5]),
        ([-1, -1, -2, -2, -2, 0], 1, [-2]),
    ]
    for nums, k, expected in cases:
        result = top_k_frequent(nums, k)
        print(f"top_k_frequent({nums}, {k}) = {result} (expected {expected})")
        assert sorted(result) == sorted(expected)
    print("All examples passed.")
