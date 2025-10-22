# 206 Reverse Linked List
# Language: Python
# First recorded: 2025-10-22 14:37:39 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            tmp = head.next
            head.next = prev
            prev = head
            head = tmp
        return prev
