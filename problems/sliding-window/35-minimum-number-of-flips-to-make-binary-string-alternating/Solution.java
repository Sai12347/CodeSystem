class Solution {
    public int minFlips(String s) {
        int n = s.length();
        int diff = 0;
        int ans = n;
        for (int i = 0; i < 2 * n - 1; i++) {
            char expected = (i & 1) == 0 ? '0' : '1';
            if (s.charAt(i % n) != expected) {
                diff++;
            }
            if (i >= n) {
                char oldExp = ((i - n) & 1) == 0 ? '0' : '1';
                if (s.charAt((i - n) % n) != oldExp) {
                    diff--;
                }
            }
            if (i >= n - 1) {
                int flips = Math.min(diff, n - diff);
                if (flips < ans) ans = flips;
            }
        }
        return ans;
    }
}
