class Solution:
    def maxPower(self, s: str) -> int:
        longest = 0
        count = 1
        for i in range (len(s)-1):
            if s[i] == s[i+1]:
                count+=1
                longest = max(count, longest)
            else:
                count = 1
        longest = max(count, longest)
        return longest