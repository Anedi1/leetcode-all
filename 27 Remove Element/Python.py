# 27 Remove Element
# Language: Python
# First recorded: 2026-11-17 20:53:10 UTC
# Resubmitted: 2026-12-27 17:45:29 UTC
# Runtime: 0 ms (beats 100%)
# Memory: 19.1 MB (beats 56.78%)

from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
