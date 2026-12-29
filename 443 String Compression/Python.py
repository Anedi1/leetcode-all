# 443 String Compression
# Language: Python
# First recorded: 2026-12-29 11:42:25 UTC
# Runtime: 2 ms (beats 37.53%)
# Memory: 19.1 MB (beats 76.84%)

class Solution:
    def compress(self, chars: list[str]) -> int:
        r, l, k = 0, 0, 0

        while r < len(chars):
            if chars[l] == chars[r]:
                r += 1
            elif r - l == 1:
                chars[k] = chars[l]
                k += 1
                l = r
            else:
                chars[k] = chars[l]
                k += 1

                for digit in str(r - l):
                    chars[k] = digit
                    k += 1

                l = r

        if r - l == 1:
            chars[k] = chars[l]
            k += 1
        else:
            chars[k] = chars[l]
            k += 1

            for digit in str(r - l):
                chars[k] = digit
                k += 1

        return k
