class Solution {
    public int maximumScore(int[] nums, int k) {
        int n = nums.length;
        int left = k, right = k;
        int curMin = nums[k];
        int best = curMin;
        while (left > 0 || right < n - 1) {
            if (left == 0) {
                right++;
                if (nums[right] < curMin) curMin = nums[right];
            } else if (right == n - 1) {
                left--;
                if (nums[left] < curMin) curMin = nums[left];
            } else if (nums[left - 1] >= nums[right + 1]) {
                left--;
                if (nums[left] < curMin) curMin = nums[left];
            } else {
                right++;
                if (nums[right] < curMin) curMin = nums[right];
            }
            int score = curMin * (right - left + 1);
            if (score > best) best = score;
        }
        return best;
    }
}
