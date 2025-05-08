# 14 Longest Common Prefix
# Language: Python
# First recorded: 2025-05-08 15:38:14 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """

        if len(strs) == 0:
            return ""

        i = 1
        j = 0
        count = 0
        string = ""
        if len(strs) == 1:
            return strs[0]
        while(j < len(strs[0])):

            temp = strs[0][j]

            if (j < len(strs[i]) and strs[i][j] == temp):
                count += 1
                if count == len(strs) - 1:
                    string += strs[i][j]
                    count = 0
                elif count != len(strs) - 1 and i >= len(strs) - 1:
                    return string
                if i >= len(strs) - 1:
                    j += 1
                    i = 0
                    count = 0
            else:
                return string

            i += 1

        return string

    # O(n*m) solution above ^^^^

#  O(n) solution below

# class Solution(object):
#     def longestCommonPrefix(self, strs):
#         solution_str = "1"
#         str_min_length = 200
#         if len(strs) == 1:
#             return str(strs[0])
#         for i in range(len(strs)):
#             if len(strs[i]) == 0:
#                 return ""
#             if len(strs[i]) < str_min_length:
#                 str_min_length = len(strs[i])
#         for i in range(len(strs)-1):
#             if strs[i+1].startswith(solution_str):
#                 continue
#             else:
#                 solution_str = "1"
#                 for j in range(str_min_length):
#                     if strs[i][0] != strs[i+1][0]:
#                         return ""
#                     while strs[i][j] == strs[i + 1][j]:
#                         if solution_str[0] == "1":
#                             solution_str = str(strs[i][j])
#                             break
#                         else:
#                             solution_str += strs[i][j]
#                             break
#                     else:
#                         break
#         if solution_str == "1":
#             return ""
#         else:
#             return solution_str
