class Solution {
    public long countReversePairs(int[] nums, int k) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1, k);
    }

    private long sort(int[] arr, int[] tmp, int l, int r, long k) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long cnt = sort(arr, tmp, l, mid, k) + sort(arr, tmp, mid + 1, r, k);
        int j = mid + 1;
        for (int i = l; i <= mid; i++) {
            while (j <= r && (long) arr[i] > k * (long) arr[j]) {
                j++;
            }
            cnt += (j - (mid + 1));
        }
        int i = l;
        j = mid + 1;
        int p = l;
        while (i <= mid && j <= r) {
            if (arr[i] <= arr[j]) tmp[p++] = arr[i++];
            else tmp[p++] = arr[j++];
        }
        while (i <= mid) tmp[p++] = arr[i++];
        while (j <= r) tmp[p++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return cnt;
    }
}
