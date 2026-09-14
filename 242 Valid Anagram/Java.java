// 242 Valid Anagram
// Language: Java
// First recorded: 2026-09-14 08:35:25 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) {
            return false;
        }

        char[] sArray = s.toCharArray();
        char[] tArray = t.toCharArray();

        Arrays.sort(sArray);
        Arrays.sort(tArray);

        return Arrays.equals(sArray, tArray);

    }
}
