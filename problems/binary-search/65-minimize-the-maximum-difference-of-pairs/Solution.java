class Solution {
    public int minimizeMax(int[] nums, int p) {
        if (p == 0) {
            return 0;
        }
        int[] arr = nums.clone();
        Arrays.sort(arr);
        int n = arr.length;
        int lo = 0, hi = arr[n - 1] - arr[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int pairs = 0;
            for (int i = 0; i + 1 < n; ) {
                if (arr[i + 1] - arr[i] <= mid) {
                    pairs++;
                    i += 2;
                } else {
                    i++;
                }
            }
            if (pairs >= p) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
