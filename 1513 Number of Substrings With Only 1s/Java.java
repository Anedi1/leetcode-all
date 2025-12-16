// 1513 Number of Substrings With Only 1s
// Language: Java
// First recorded: 2025-12-16 18:35:15 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int numSub(String s) {
        long count = 0;
        long res = 0;
        final int MOD = 1_000_000_007;

        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '1') {
                count++;
                res += count;
            } else {
                count = 0;
            }
        }

        return (int) (res % MOD);
    }
}
