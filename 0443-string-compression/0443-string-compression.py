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