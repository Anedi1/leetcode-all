# 160 Intersection of Two Linked Lists
# Language: Python
# First recorded: 2025-06-02 13:31:27 UTC
# Runtime: Not recorded
# Memory: Not recorded

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA, headB):
        """
        :type head1, head1: ListNode
        :rtype: ListNode
        """
        count = 0
        count1 = 0
        count2 = 0
        temp1 = headA
        temp2 = headB
        while temp1.next is not None:
            temp1 = temp1.next
            count1 += 1
        while temp2.next is not None:
            temp2 = temp2.next
            count2 += 1
        if temp1 != temp2:
            return None

        while count2 < count1:
            headA = headA.next
            count1 -= 1

        while count1 < count2:
            headB = headB.next
            count2 -= 1

        while headA != headB:
            headA = headA.next
            headB = headB.next

        return headA
