class Solution {
    public long countZeroSumSubarrays(int[] nums) {
        Map<Long, Integer> cnt = new HashMap<>();
        cnt.put(0L, 1);
        long pref = 0;
        long ans = 0;
        for (int x : nums) {
            pref += x;
            int c = cnt.getOrDefault(pref, 0);
            ans += c;
            cnt.put(pref, c + 1);
        }
        return ans;
    }
}
