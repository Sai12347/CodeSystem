class Solution {
    public int numWays(String s) {
        long MOD = 1_000_000_007L;
        int n = s.length();
        int ones = 0;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '1') {
                ones++;
            }
        }
        if (ones % 3 != 0) {
            return 0;
        }
        if (ones == 0) {
            return (int) ((((long) (n - 1) * (n - 2)) / 2) % MOD);
        }
        int target = ones / 3;
        int count = 0;
        long ways1 = 0;
        long ways2 = 0;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '1') {
                count++;
            }
            if (count == target) {
                ways1++;
            } else if (count == 2 * target) {
                ways2++;
            }
        }
        return (int) ((ways1 * ways2) % MOD);
    }
}
