class Solution {
    public int countKWindowsCoveringReq(String s, String req, int k) {
        int n = s.length();
        if (k > n || k < req.length()) {
            return 0;
        }
        boolean[] need = new boolean[26];
        for (int i = 0; i < req.length(); i++) {
            need[req.charAt(i) - 'a'] = true;
        }
        int[] have = new int[26];
        int missing = req.length();
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (need[idx] && have[idx] == 0) {
                missing--;
            }
            have[idx]++;
            if (i >= k) {
                int out = s.charAt(i - k) - 'a';
                have[out]--;
                if (need[out] && have[out] == 0) {
                    missing++;
                }
            }
            if (i >= k - 1 && missing == 0) {
                ans++;
            }
        }
        return ans;
    }
}
