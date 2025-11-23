// 347 Top K Frequent Elements
// Language: Java
// First recorded: 2025-11-23 14:17:52 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        HashMap<Integer, Integer> result = new HashMap<>();
        for (int n : nums) {
            result.put(n, result.getOrDefault(n, 0) + 1);
        }

        int[] ans = new int[k];
        int index = 0;
        for(int i = nums.length; i >= 0 && index < k; i--) {
            if(result.containsValue(i)) {
                for(Map.Entry<Integer, Integer> entry : result.entrySet()) {
                    if(entry.getValue() == i && index < k) {
                        ans[index] = entry.getKey();
                        index++;
                    }
                }
            }
        }

        return ans;
    }
}
