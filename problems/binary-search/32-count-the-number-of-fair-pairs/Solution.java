class Solution {
    public long countFairPairs(int[] nums, int lower, int upper) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        long ans = 0;
        for (int i = 0; i < n - 1; i++) {
            long minNeed = (long) lower - arr[i];
            long maxNeed = (long) upper - arr[i];
            int l = i + 1, r = n;
            while (l < r) {
                int mid = (l + r) >>> 1;
                if (arr[mid] < minNeed) {
                    l = mid + 1;
                } else {
                    r = mid;
                }
            }
            int left = l;
            l = i + 1;
            r = n;
            while (l < r) {
                int mid = (l + r) >>> 1;
                if (arr[mid] <= maxNeed) {
                    l = mid + 1;
                } else {
                    r = mid;
                }
            }
            ans += l - left;
        }
        return ans;
    }
}
