class Solution {
    public int[] lomutoPartition(int[] nums) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int pivot = arr[n - 1];
        int store = 0;
        for (int j = 0; j < n - 1; j++) {
            if (arr[j] <= pivot) {
                int t = arr[store]; arr[store] = arr[j]; arr[j] = t;
                store++;
            }
        }
        int t = arr[store]; arr[store] = arr[n - 1]; arr[n - 1] = t;
        return arr;
    }
}
