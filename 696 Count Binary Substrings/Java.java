// 696 Count Binary Substrings
// Language: Java
// First recorded: 2025-11-25 08:14:41 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int countBinarySubstrings(String s) {
        int curr = 1, prev = 0;
        int result = 0;
        for(int i = 0; i < s.length()-1; i++) {
            if (s.charAt(i) != s.charAt(i+1)) {
                result += Math.min(prev, curr);
                prev = curr;
                curr = 1;
            } else {
               curr+=1;
            }

        }
        result += Math.min(prev, curr);
        return result;
    }
}
