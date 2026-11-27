class Solution {
    public int minOperations(int[] nums, int x) {
        long total = 0;
        for (int v : nums) {
            total += v;
        }
        long target = total - x;
        int n = nums.length;
        if (target < 0) {
            return -1;
        }
        if (target == 0) {
            return n;
        }
        int left = 0;
        long curr = 0;
        int best = -1;
        for (int right = 0; right < n; right++) {
            curr += nums[right];
            while (curr > target && left <= right) {
                curr -= nums[left++];
            }
            if (curr == target) {
                int len = right - left + 1;
                if (len > best) {
                    best = len;
                }
            }
        }
        return best == -1 ? -1 : n - best;
    }
}
