class Solution {
    public int minSwaps(int[] nums) {
        int n = nums.length;
        int k = 0;
        for (int v : nums) k += v;
        if (k <= 1 || k == n) return 0;
        int ones = 0;
        for (int i = 0; i < k; i++) ones += nums[i];
        int maxOnes = ones;
        for (int i = k; i < n + k - 1; i++) {
            ones += nums[i % n] - nums[(i - k) % n];
            if (ones > maxOnes) maxOnes = ones;
        }
        return k - maxOnes;
    }
}
