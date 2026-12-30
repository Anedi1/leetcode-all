// 125 Valid Palindrome
// Language: Java
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public boolean isPalindrome(String s) {
        String res = s.replaceAll("[^a-zA-Z0-9]", "").toLowerCase();
        int l = 0;
        int r = res.length() - 1;

        while (l < r) {
            if (res.charAt(l) != res.charAt(r) ) {
                return false;
            }
            l += 1;
            r -= 1;
        }
        return true;
    }
}
