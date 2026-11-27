class Solution {
    public long countSubarraysAtMostKDistinct(int[] nums, int k) {
        if (k == 0) {
            return 0L;
        }
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);
            while (freq.size() > k) {
                int lv = nums[left++];
                int c = freq.get(lv) - 1;
                if (c == 0) {
                    freq.remove(lv);
                } else {
                    freq.put(lv, c);
                }
            }
            ans += right - left + 1;
        }
        return ans;
    }
}
