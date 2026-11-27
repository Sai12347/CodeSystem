class Solution {
    public int specialArray(int[] nums) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        int lo = 1, hi = n;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            int l = 0, r = n;
            while (l < r) {
                int m = (l + r) >>> 1;
                if (arr[m] < mid) {
                    l = m + 1;
                } else {
                    r = m;
                }
            }
            int cnt = n - l;
            if (cnt == mid) {
                return mid;
            }
            if (cnt > mid) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return -1;
    }
}
