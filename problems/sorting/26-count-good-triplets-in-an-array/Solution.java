class Solution {
    public long goodTriplets(int[] nums1, int[] nums2) {
        int n = nums1.length;
        int[] pos2 = new int[n];
        for (int i = 0; i < n; i++) pos2[nums2[i]] = i;
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) arr[i] = pos2[nums1[i]];
        int[] leftSmaller = new int[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(arr, idx, tmp, leftSmaller, 0, n - 1);
        long ans = 0L;
        for (int j = 0; j < n; j++) {
            long ls = leftSmaller[j];
            long rightSmaller = arr[j] - ls;
            long rg = (n - 1 - j) - rightSmaller;
            ans += ls * rg;
        }
        return ans;
    }

    private void sort(int[] arr, int[] idx, int[] tmp, int[] leftSmaller, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(arr, idx, tmp, leftSmaller, l, mid);
        sort(arr, idx, tmp, leftSmaller, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (arr[idx[i]] < arr[idx[j]]) {
                tmp[k++] = idx[i++];
            } else {
                leftSmaller[idx[j]] += (i - l);
                tmp[k++] = idx[j++];
            }
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) {
            leftSmaller[idx[j]] += (mid - l + 1);
            tmp[k++] = idx[j++];
        }
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }
}
