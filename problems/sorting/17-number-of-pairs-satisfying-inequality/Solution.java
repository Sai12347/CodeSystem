class Solution {
    public long numberOfPairs(int[] nums1, int[] nums2, int diff) {
        int n = nums1.length;
        int[] d = new int[n];
        for (int i = 0; i < n; i++) d[i] = nums1[i] - nums2[i];
        int[] tmp = new int[n];
        return sort(d, tmp, 0, n - 1, diff);
    }

    private long sort(int[] d, int[] tmp, int l, int r, int diff) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long cnt = sort(d, tmp, l, mid, diff) + sort(d, tmp, mid + 1, r, diff);
        int j = mid + 1;
        for (int i = l; i <= mid; i++) {
            while (j <= r && (long) d[i] > (long) d[j] + diff) j++;
            cnt += (r - j + 1);
        }
        int i = l;
        j = mid + 1;
        int k = l;
        while (i <= mid && j <= r) {
            if (d[i] <= d[j]) tmp[k++] = d[i++];
            else tmp[k++] = d[j++];
        }
        while (i <= mid) tmp[k++] = d[i++];
        while (j <= r) tmp[k++] = d[j++];
        System.arraycopy(tmp, l, d, l, r - l + 1);
        return cnt;
    }
}
