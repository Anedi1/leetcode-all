# 128 Longest Consecutive Sequence
# Language: Python
# First recorded: 2025-11-05 12:15:58 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        length = 0
        res = 0
        for n in s:
            if n - 1 not in s: # Only starts counting if n is start of sequence
                current = n
                length = 1
                while current + 1 in s:
                    current += 1
                    length += 1
                res = max(res, length)
        return res
