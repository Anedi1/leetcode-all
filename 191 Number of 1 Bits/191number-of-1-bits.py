class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        temp = -1
        i = 0
        count = 0
        while (n != 0):
            temp = n % 2
            n /= 2
            if temp != 0:
                count += 1

        return count