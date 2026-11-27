class Solution {
    public int longestZeroSumSubarray(int[] nums) {
        Map<Long, Integer> first = new HashMap<>();
        first.put(0L, -1);
        long pref = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            pref += nums[i];
            Integer prev = first.get(pref);
            if (prev != null) {
                int len = i - prev;
                if (len > ans) {
                    ans = len;
                }
            } else {
                first.put(pref, i);
            }
        }
        return ans;
    }
}
