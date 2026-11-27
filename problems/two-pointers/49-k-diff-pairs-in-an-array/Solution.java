class Solution {
    public int findPairs(int[] nums, int k) {
        Arrays.sort(nums);
        int n = nums.length;
        int left = 0;
        int right = 1;
        int count = 0;
        while (left < n && right < n) {
            if (right <= left) {
                right = left + 1;
                continue;
            }
            long diff = (long) nums[right] - nums[left];
            if (diff < k) {
                right++;
            } else if (diff > k) {
                left++;
            } else {
                count++;
                left++;
                while (left < n && nums[left] == nums[left - 1]) {
                    left++;
                }
            }
        }
        return count;
    }
}
