# 88 Merge Sorted Array
# Language: Python
# First recorded: 2026-11-18 10:40:14 UTC
# Runtime: 1 ms (beats 10.78%)
# Memory: 19.3 MB (beats 60.54%)

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        m = m - 1
        n = n - 1
        while m >= 0 and n >= 0:
            if nums1[m] > nums2[n]:
                nums1[m + n + 1] = nums1[m]
                m -= 1
            else:
                nums1[m + n + 1] = nums2[n]
                n -= 1

        while n >= 0:
            nums1[n] = nums2[n]
            n -= 1
