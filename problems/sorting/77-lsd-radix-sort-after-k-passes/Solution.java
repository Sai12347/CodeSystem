class Solution {
    public int[] lsdRadixSortPasses(int[] nums, int k) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] buf = new int[n];
        long exp = 1L;
        for (int pass = 0; pass < k; pass++) {
            int[] cnt = new int[10];
            for (int x : arr) {
                cnt[(int) ((x / exp) % 10)]++;
            }
            for (int d = 1; d < 10; d++) {
                cnt[d] += cnt[d - 1];
            }
            for (int i = n - 1; i >= 0; i--) {
                int d = (int) ((arr[i] / exp) % 10);
                buf[--cnt[d]] = arr[i];
            }
            int[] tmp = arr;
            arr = buf;
            buf = tmp;
            exp *= 10L;
        }
        return arr;
    }
}
