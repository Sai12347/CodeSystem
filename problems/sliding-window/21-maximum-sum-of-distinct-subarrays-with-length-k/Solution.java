class Solution {
    public long maximumSubarraySum(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        long windowSum = 0;
        long best = 0;
        for (int i = 0; i < nums.length; i++) {
            int val = nums[i];
            windowSum += val;
            freq.merge(val, 1, Integer::sum);
            if (i >= k) {
                int out = nums[i - k];
                windowSum -= out;
                int c = freq.get(out) - 1;
                if (c == 0) {
                    freq.remove(out);
                } else {
                    freq.put(out, c);
                }
            }
            if (i >= k - 1 && freq.size() == k && windowSum > best) {
                best = windowSum;
            }
        }
        return best;
    }
}
