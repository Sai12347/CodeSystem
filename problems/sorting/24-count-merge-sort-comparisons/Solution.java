class Solution {
    public long countMergeComparisons(int[] nums) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1);
    }

    private long sort(int[] arr, int[] tmp, int l, int r) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long comps = sort(arr, tmp, l, mid) + sort(arr, tmp, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            comps++;
            if (arr[i] <= arr[j]) tmp[k++] = arr[i++];
            else tmp[k++] = arr[j++];
        }
        while (i <= mid) tmp[k++] = arr[i++];
        while (j <= r) tmp[k++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return comps;
    }
}
