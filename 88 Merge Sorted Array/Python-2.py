# 88 Merge Sorted Array
# Language: Python
# First recorded: 2026-11-25 11:14:14 UTC
# Runtime: 1 ms (beats 11.2%)
# Memory: 19.2 MB (beats 81.34%)

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        n1 = m - 1
        n2 = n - 1
        n = n + m - 1

        while n1 >= 0 and n2 >= 0:
            if nums1[n1] > nums2[n2]:
                nums1[n] = nums1[n1]
                n1 -= 1
            else:
                nums1[n] = nums2[n2]
                n2 -= 1

            n -= 1

        while n2 >= 0:
            nums1[n] = nums2[n2]
            n2 -= 1
            n -= 1
