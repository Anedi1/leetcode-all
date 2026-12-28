class Solution:
    def reverseWords(self, s: str) -> str:
        stack = []
        temp = ""

        for i in range(len(s)):
            if s[i] != " ":
                temp += s[i]
            elif temp:
                stack.append(temp)
                temp = ""

        if temp:
            stack.append(temp)

        return " ".join(stack[::-1])
