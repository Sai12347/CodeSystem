class Solution {
    public long countPairsInRange(int[] nums, int lower, int upper) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1, lower, upper);
    }

    private long sort(int[] arr, int[] tmp, int l, int r, long lower, long upper) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long cnt = sort(arr, tmp, l, mid, lower, upper) + sort(arr, tmp, mid + 1, r, lower, upper);
        int lo = mid + 1, hi = mid + 1;
        for (int i = l; i <= mid; i++) {
            long needLo = (long) arr[i] + lower;
            long needHi = (long) arr[i] + upper;
            while (lo <= r && (long) arr[lo] < needLo) lo++;
            while (hi <= r && (long) arr[hi] <= needHi) hi++;
            cnt += (hi - lo);
        }
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (arr[i] <= arr[j]) tmp[k++] = arr[i++];
            else tmp[k++] = arr[j++];
        }
        while (i <= mid) tmp[k++] = arr[i++];
        while (j <= r) tmp[k++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return cnt;
    }
}
