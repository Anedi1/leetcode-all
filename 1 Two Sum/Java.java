// 1 Two Sum
// Language: Java
// First recorded: 2024-05-03 09:47:44 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        for (int count = 0; count < nums.length; count++) {
            for (int count2 = count + 1; count2 < nums.length; count2++) {
                if (nums[count] + nums[count2] == target) {
                    return new int[]{count, count2};
                }
            }
        }

        return nums;
    }
}
