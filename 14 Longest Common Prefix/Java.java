// 14 Longest Common Prefix
// Language: Java
// First recorded: 2024-10-07 19:42:54 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public String longestCommonPrefix(String[] strs) {
        StringBuilder sb = new StringBuilder();
        int count = 0;
        String longestString = "";
        boolean notMatching = false;
        sb.append(strs[0]);
        for (int i = 0; i < strs.length; i++) {
            for (int j = 0; j < strs[i].length() && j < sb.toString().length(); j++) {
                if (sb.toString().charAt(j) == strs[i].charAt(j) && count < strs[i].length() && count < sb.toString().length() && !notMatching) {
                    count++;
                } else {
                    notMatching = true;
                }
            }
            notMatching = false;
            sb.delete(count, sb.length());
            count = 0;
            longestString = sb.toString();
        }
        longestString = sb.toString();
        return longestString;
    }
}
