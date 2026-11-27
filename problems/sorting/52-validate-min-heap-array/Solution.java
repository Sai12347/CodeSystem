class Solution {
    public boolean isMinHeap(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n / 2; i++) {
            int left = 2 * i + 1;
            int right = left + 1;
            if (nums[i] > nums[left]) {
                return false;
            }
            if (right < n && nums[i] > nums[right]) {
                return false;
            }
        }
        return true;
    }
}
