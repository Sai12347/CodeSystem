class Solution {
    public boolean canSortByModKSwaps(int[] nums, int k) {
        int n = nums.length;
        if (k == 1) return true;
        int[] arr = new int[n];
        for (int r = 0; r < k; r++) {
            int size = (n - 1 - r) / k + 1;
            int[] group = new int[size];
            for (int j = 0, idx = r; idx < n; j++, idx += k) {
                group[j] = nums[idx];
            }
            Arrays.sort(group);
            for (int j = 0, idx = r; idx < n; j++, idx += k) {
                arr[idx] = group[j];
            }
        }
        for (int i = 0; i < n - 1; i++) {
            if (arr[i] > arr[i + 1]) return false;
        }
        return true;
    }
}
