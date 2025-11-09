# 3 Longest Substring Without Repeating Characters
# Language: Python
# First recorded: 2025-11-09 15:12:53 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_index = {}
        max_length = 0
        start = 0

        for i in range(len(s)):
            char = s[i]
            if char in last_index and last_index[char] >= start:
                start = last_index[char] + 1

            last_index[char] = i
            max_length = max(max_length, i - start + 1)

        return max_length
