class Solution {
    public int longestMaxFreqAtMostK(String s, int k) {
        int[] cnt = new int[26];
        int left = 0;
        int ans = 0;
        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            cnt[idx]++;
            while (cnt[idx] > k) {
                cnt[s.charAt(left++) - 'a']--;
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;
    }
}
