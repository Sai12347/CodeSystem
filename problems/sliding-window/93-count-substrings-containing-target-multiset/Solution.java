class Solution {
    public long validSubstringCount(String word1, String word2) {
        int n = word1.length(), m = word2.length();
        if (m > n) {
            return 0L;
        }
        int[] need = new int[26];
        for (int i = 0; i < m; i++) {
            need[word2.charAt(i) - 'a']++;
        }
        int missing = m;
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int idx = word1.charAt(right) - 'a';
            if (need[idx] > 0) {
                missing--;
            }
            need[idx]--;
            while (missing == 0) {
                ans += n - right;
                int lidx = word1.charAt(left++) - 'a';
                need[lidx]++;
                if (need[lidx] > 0) {
                    missing++;
                }
            }
        }
        return ans;
    }
}
