# 234 Palindrome Linked List
# Language: Python
# First recorded: 2025-06-09 11:21:26 UTC
# Runtime: Not recorded
# Memory: Not recorded

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        nums = []

        while head:
            nums.append(head.val)
            head = head.next

        l, r = 0, len(nums) - 1

        while l <= r:
            if nums[l] != nums[r]:
                return False
            l += 1
            r -= 1
        return True
