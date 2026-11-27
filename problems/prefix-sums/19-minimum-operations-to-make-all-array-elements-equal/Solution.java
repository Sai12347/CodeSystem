class Solution {
    public List<Long> minOperations(int[] nums, int[] queries) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + arr[i];
        }
        long total = pref[n];
        List<Long> ans = new ArrayList<>(queries.length);
        for (int q : queries) {
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (arr[mid] < q) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            long leftCost = (long) q * lo - pref[lo];
            long rightCost = (total - pref[lo]) - (long) q * (n - lo);
            ans.add(leftCost + rightCost);
        }
        return ans;
    }
}
