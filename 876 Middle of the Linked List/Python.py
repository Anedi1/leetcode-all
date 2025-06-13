# 876 Middle of the Linked List
# Language: Python
# First recorded: 2025-06-13 21:38:26 UTC
# Runtime: Not recorded
# Memory: Not recorded

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        fast = head
        slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        return slow
