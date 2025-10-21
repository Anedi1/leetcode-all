# 543 Diameter of Binary Tree
# Language: Python
# First recorded: 2025-10-21 10:05:47 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.length = 0

        def dfs(node):
            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            self.length = max(self.length, left + right)
            return max(left, right) + 1
        dfs(root)
        return self.length
