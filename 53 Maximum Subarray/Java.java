// 53 Maximum Subarray
// Language: Java
// First recorded: 2025-11-27 15:44:39 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int maxSubArray(int[] nums) {
        int total = nums[0];
        int max = nums[0];
        for(int i = 1; i < nums.length; i++) {
            if (total+nums[i] < nums[i]) {
                total = 0;
                total += nums[i];
            } else {
                total += nums[i];
            }
            max = Math.max(max, total);
        }
        return max;
    }
}
