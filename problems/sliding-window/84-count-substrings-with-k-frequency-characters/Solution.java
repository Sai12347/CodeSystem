class Solution {
    public long numberOfSubstrings(String s, int k) {
        int n = s.length();
        int[] cnt = new int[26];
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            cnt[idx]++;
            while (cnt[idx] >= k) {
                ans += n - right;
                cnt[s.charAt(left++) - 'a']--;
            }
        }
        return ans;
    }
}
