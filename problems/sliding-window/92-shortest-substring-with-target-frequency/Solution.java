class Solution {
    public int minWindowLength(String s, String t) {
        int n = s.length(), m = t.length();
        if (m > n) {
            return 0;
        }
        int[] need = new int[26];
        for (int i = 0; i < m; i++) {
            need[t.charAt(i) - 'a']++;
        }
        int missing = m;
        int left = 0;
        int ans = n + 1;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            if (need[idx] > 0) {
                missing--;
            }
            need[idx]--;
            while (missing == 0) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                int lidx = s.charAt(left++) - 'a';
                need[lidx]++;
                if (need[lidx] > 0) {
                    missing++;
                }
            }
        }
        return ans > n ? 0 : ans;
    }
}
