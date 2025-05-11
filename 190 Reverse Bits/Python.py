# 190 Reverse Bits
# Language: Python
# First recorded: 2025-05-11 12:48:57 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    # @param n, an integer
    # @return an integer
    def reverseBits(self, n):
        reversed_bits = 0
        for _ in range(32):
            reversed_bits = (reversed_bits << 1) | (n & 1)
            n >>= 1

        return reversed_bits
