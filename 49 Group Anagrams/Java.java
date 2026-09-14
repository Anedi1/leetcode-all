// 49 Group Anagrams
// Language: Java
// First recorded: 2026-09-14 17:39:53 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        HashMap<String, ArrayList<String>> map = new HashMap<>();

        for (int i = 0; i < strs.length; i++) {

            char[] chars = strs[i].toCharArray();
            Arrays.sort(chars);
            String sorted = new String(chars);

            if (map.containsKey(sorted)) {
                map.get(sorted).add(strs[i]);
            } else {
                map.put(sorted, new ArrayList<>());
                map.get(sorted).add(strs[i]);
            }
        }
        return new ArrayList<>(map.values());
    }
}
