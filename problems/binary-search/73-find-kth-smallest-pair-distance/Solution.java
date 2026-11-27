class Solution {
    public int smallestDistancePair(int[] nums, int k) {
        int[] arr = nums.clone();
        Arrays.sort(arr);
        int n = arr.length;
        int lo = 0, hi = arr[n - 1] - arr[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long cnt = 0;
            int left = 0;
            for (int right = 0; right < n; right++) {
                while (arr[right] - arr[left] > mid) {
                    left++;
                }
                cnt += right - left;
            }
            if (cnt >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
