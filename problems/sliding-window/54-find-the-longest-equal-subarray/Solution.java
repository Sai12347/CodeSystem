class Solution {
    public int longestEqualSubarray(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int maxFreq = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            int count = freq.getOrDefault(val, 0) + 1;
            freq.put(val, count);
            if (count > maxFreq) {
                maxFreq = count;
            }
            if ((right - left + 1) - maxFreq > k) {
                int lv = nums[left++];
                freq.put(lv, freq.get(lv) - 1);
            }
        }
        return maxFreq;
    }
}
