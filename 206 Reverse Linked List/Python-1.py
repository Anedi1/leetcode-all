# 206 Reverse Linked List
# Language: Python
# First recorded: 2025-06-10 09:57:53 UTC
# Runtime: Not recorded
# Memory: Not recorded

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        prev = None
        while head:
            tmp = head.next
            head.next = prev
            prev = head
            head = tmp

        return prev
