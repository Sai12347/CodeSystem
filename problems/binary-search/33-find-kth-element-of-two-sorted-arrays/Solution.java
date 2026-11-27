class Solution {
    public int kthElement(int[] nums1, int[] nums2, int k) {
        int[] a = nums1, b = nums2;
        if (a.length > b.length) {
            int[] tmp = a;
            a = b;
            b = tmp;
        }
        int m = a.length, n = b.length;
        int lo = Math.max(0, k - n);
        int hi = Math.min(k, m);
        while (lo <= hi) {
            int i = (lo + hi) >>> 1;
            int j = k - i;
            long aLeft = i > 0 ? a[i - 1] : Long.MIN_VALUE;
            long aRight = i < m ? a[i] : Long.MAX_VALUE;
            long bLeft = j > 0 ? b[j - 1] : Long.MIN_VALUE;
            long bRight = j < n ? b[j] : Long.MAX_VALUE;
            if (aLeft <= bRight && bLeft <= aRight) {
                return (int) Math.max(aLeft, bLeft);
            }
            if (aLeft > bRight) {
                hi = i - 1;
            } else {
                lo = i + 1;
            }
        }
        return -1;
    }
}
