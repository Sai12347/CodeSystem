class Solution {
    public int longestSemiRepetitiveSubstring(String s) {
        int n = s.length();
        int left = 0;
        int pairs = 0;
        int best = 1;
        for (int right = 1; right < n; right++) {
            if (s.charAt(right) == s.charAt(right - 1)) {
                pairs++;
            }
            while (pairs > 1) {
                if (s.charAt(left) == s.charAt(left + 1)) {
                    pairs--;
                }
                left++;
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
