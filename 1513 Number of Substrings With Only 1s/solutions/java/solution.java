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