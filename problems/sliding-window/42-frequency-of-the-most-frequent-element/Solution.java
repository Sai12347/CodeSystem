class Solution {
    public int maxFrequency(int[] nums, int k) {
        Arrays.sort(nums);
        int l = 0, best = 1;
        long windowSum = 0;
        for (int r = 0; r < nums.length; r++) {
            windowSum += nums[r];
            while ((long) nums[r] * (r - l + 1) - windowSum > k) {
                windowSum -= nums[l];
                l++;
            }
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;
    }
}
