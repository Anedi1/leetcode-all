// 128 Longest Consecutive Sequence
// Language: Java
// First recorded: 2025-11-25 11:32:18 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int longestConsecutive(int[] nums) {
        HashSet<Integer> set = new HashSet<>();
        for(int num : nums) {
            set.add(num);
        }
        int tempLen = 1, length = 0;
        int count = 1;
        for(int num : set) {
            if(!set.contains(num-1)) {
                count = 1;
                tempLen = 1;
                while(set.contains(num+count)) {
                    tempLen+=1;
                    count+=1;
                }
                length = Math.max(length, tempLen);
            }
        }
        return length;
    }
}
