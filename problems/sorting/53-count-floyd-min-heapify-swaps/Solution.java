class Solution {
    public int countHeapifySwaps(int[] nums) {
        int n = nums.length;
        int[] a = Arrays.copyOf(nums, n);
        int swaps = 0;
        for (int start = n / 2 - 1; start >= 0; start--) {
            int i = start;
            while (true) {
                int left = 2 * i + 1;
                if (left >= n) {
                    break;
                }
                int best = left;
                int right = left + 1;
                if (right < n && a[right] < a[left]) {
                    best = right;
                }
                if (a[best] < a[i]) {
                    int tmp = a[i];
                    a[i] = a[best];
                    a[best] = tmp;
                    swaps++;
                    i = best;
                } else {
                    break;
                }
            }
        }
        return swaps;
    }
}
