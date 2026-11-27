class Solution {
    public int countKWindowsAtLeastMDistinct(String s, int k, int m) {
        int n = s.length();
        if (k > n || m > k) {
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
            if (i >= k - 1 && distinct >= m) {
                ans++;
            }
        }
        return ans;
    }
}
