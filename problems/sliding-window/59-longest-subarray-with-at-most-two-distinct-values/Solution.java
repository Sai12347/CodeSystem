class Solution {
    public int longestSubarrayAtMostTwoDistinct(int[] nums) {
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);
            while (freq.size() > 2) {
                int lv = nums[left++];
                int c = freq.get(lv) - 1;
                if (c == 0) {
                    freq.remove(lv);
                } else {
                    freq.put(lv, c);
                }
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
