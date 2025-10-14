# 257 Binary Tree Paths
# Language: Python
# First recorded: 2025-10-14 09:14:30 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        res = []

        def dfs(node, path):
            if node is None:
                return
            path.append(str(node.val))
            if node.left is None and node.right is None:
                res.append("->".join(path))
                return
            dfs(node.left, path[:])
            dfs(node.right, path[:])
        dfs(root, [])
        return res
