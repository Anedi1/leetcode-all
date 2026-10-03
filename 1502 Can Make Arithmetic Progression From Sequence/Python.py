# 1502 Can Make Arithmetic Progression From Sequence
# Language: Python
# First recorded: 2026-10-03 18:40:48 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()

        difference = arr[1] - arr[0]

        for i in range(2, len(arr)):
            if arr[i] - arr[i - 1] != difference:
                return False

        return True
