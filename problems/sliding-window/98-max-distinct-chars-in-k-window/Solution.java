class Solution {
    public int maxDistinctInKWindow(String s, int k) {
        int[] cnt = new int[26];
        int distinct = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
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
            if (i >= k - 1 && distinct > ans) {
                ans = distinct;
            }
        }
        return ans;
    }
}
