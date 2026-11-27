class Solution {
    public long kthSmallestProduct(int[] nums1, int[] nums2, long k) {
        int m = nums1.length, n = nums2.length;
        int negEnd = 0;
        while (negEnd < m && nums1[negEnd] < 0) {
            negEnd++;
        }
        int posStart = negEnd;
        while (posStart < m && nums1[posStart] == 0) {
            posStart++;
        }
        long zeroCnt = posStart - negEnd;

        long c1 = (long) nums1[0] * nums2[0];
        long c2 = (long) nums1[0] * nums2[n - 1];
        long c3 = (long) nums1[m - 1] * nums2[0];
        long c4 = (long) nums1[m - 1] * nums2[n - 1];
        long lo = Math.min(Math.min(c1, c2), Math.min(c3, c4));
        long hi = Math.max(Math.max(c1, c2), Math.max(c3, c4));

        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = mid >= 0 ? zeroCnt * n : 0L;
            if (mid >= 0) {
                int j = n - 1;
                for (int i = posStart; i < m; i++) {
                    long a = nums1[i];
                    while (j >= 0 && a * nums2[j] > mid) {
                        j--;
                    }
                    cnt += j + 1;
                }
                j = n;
                for (int i = 0; i < negEnd; i++) {
                    long a = nums1[i];
                    while (j > 0 && a * nums2[j - 1] <= mid) {
                        j--;
                    }
                    cnt += n - j;
                }
            } else {
                int j = 0;
                for (int i = posStart; i < m; i++) {
                    long a = nums1[i];
                    while (j < n && a * nums2[j] <= mid) {
                        j++;
                    }
                    cnt += j;
                }
                j = 0;
                for (int i = 0; i < negEnd; i++) {
                    long a = nums1[i];
                    while (j < n && a * nums2[j] > mid) {
                        j++;
                    }
                    cnt += n - j;
                }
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
