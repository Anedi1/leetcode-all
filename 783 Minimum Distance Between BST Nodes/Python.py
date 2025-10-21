# 783 Minimum Distance Between BST Nodes
# Language: Python
# First recorded: 2025-10-21 07:41:07 UTC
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
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        count = 100000
        prev = None
        def dfs(node):
            nonlocal prev, count
            if node is None:
                return

            dfs(node.left)

            if prev is not None:
                count = min(count, node.val - prev)
            prev = node.val
            dfs(node.right)
        dfs(root)
        return count
