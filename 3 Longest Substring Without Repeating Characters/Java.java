// 3 Longest Substring Without Repeating Characters
// Language: Java
// First recorded: 2025-11-25 09:24:09 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {

        int start = 0;
        int length = 0;
        int temp = 0;
        HashMap<Character, Integer> res = new HashMap<>();
        for(int end = 0; end < s.length(); end++) {
            if (res.containsKey(s.charAt(end))) {
                start = Math.max(res.get(s.charAt(end))+1, start);
            }
            res.put(s.charAt(end), end);
            length = Math.max(length, end - start + 1);
        }
        return length;
    }
}
