// 35 Search Insert Position
// Language: Java
// First recorded: 2025-02-28 19:29:41 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int searchInsert(int[] nums, int target) {
        int l = 0;
        int r = nums.length-1;
        int m=0;
        while (l <= r) {
            m = ( (l+r) / 2);
            if (nums[m] < target) {
                l = m + 1;
            } else if (nums[m] > target) {
                r = m - 1;
            }
            else {
                return m;
            }
        }
        if (nums[m] < target) {
            return m+1;
        }
        return m;

    }
}
