class Solution {
    public int[] applyOperations(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n - 1; i++) {
            if (nums[i] == nums[i + 1]) {
                nums[i] *= 2;
                nums[i + 1] = 0;
            }
        }
        int w = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] != 0) {
                if (i != w) {
                    int tmp = nums[w];
                    nums[w] = nums[i];
                    nums[i] = tmp;
                }
                w++;
            }
        }
        return nums;
    }
}
