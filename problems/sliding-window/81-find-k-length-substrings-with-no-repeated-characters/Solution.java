class Solution {
    public int numKLenSubstrNoRepeats(String s, int k) {
        int n = s.length();
        if (k > 26 || k > n) {
            return 0;
        }
        int[] cnt = new int[26];
        int distinct = 0;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (cnt[idx] == 0) {
                distinct++;
            }
            cnt[idx]++;
            if (i >= k) {
                int out = s.charAt(i - k) - 'a';
                cnt[out]--;
                if (cnt[out] == 0) {
                    distinct--;
                }
            }
            if (i >= k - 1 && distinct == k) {
                ans++;
            }
        }
        return ans;
    }
}
