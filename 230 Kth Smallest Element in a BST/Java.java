// 230 Kth Smallest Element in a BST
// Language: Java
// First recorded: 2025-11-28 10:19:14 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    int count = 0;
    int result = 0;
    public int kthSmallest(TreeNode root, int k) {
        helper(root, k);
        return result;
    }
    public void helper(TreeNode node, int k) {
        if (node == null) {
            return;
        }

        helper(node.left, k);

        count++;
        if (count == k) {
            result = node.val;
            return;
        }

        helper(node.right, k);
    }

}
