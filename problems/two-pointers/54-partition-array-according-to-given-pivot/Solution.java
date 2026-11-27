class Solution {
    public int[] pivotArray(int[] nums, int pivot) {
        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, pivot);
        int left = 0;
        int right = n - 1;
        for (int i = 0; i < n; i++) {
            if (nums[i] < pivot) {
                res[left++] = nums[i];
            }
            int j = n - 1 - i;
            if (nums[j] > pivot) {
                res[right--] = nums[j];
            }
        }
        return res;
    }
}
