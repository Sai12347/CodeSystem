class Solution {
    public int shortestSubarraySumK(int[] nums, int k) {
        int n = nums.length;
        Map<Long, Integer> last = new HashMap<>();
        last.put(0L, -1);
        long pref = 0;
        int ans = n + 1;
        for (int i = 0; i < n; i++) {
            pref += nums[i];
            Integer prev = last.get(pref - k);
            if (prev != null) {
                int len = i - prev;
                if (len < ans) {
                    ans = len;
                }
            }
            last.put(pref, i);
        }
        return ans <= n ? ans : -1;
    }
}
