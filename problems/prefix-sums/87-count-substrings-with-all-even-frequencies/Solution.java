class Solution {
    public long countEvenFreqSubstrings(String s) {
        int[] cnt = new int[1024];
        cnt[0] = 1;
        int mask = 0;
        long ans = 0;
        for (int i = 0; i < s.length(); i++) {
            mask ^= 1 << (s.charAt(i) - 'a');
            ans += cnt[mask];
            cnt[mask]++;
        }
        return ans;
    }
}
