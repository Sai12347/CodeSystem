class Solution {
    public long kthSmallestAdditionTable(int[] rowVals, int[] colVals, long k) {
        int m = rowVals.length, n = colVals.length;
        long lo = (long) rowVals[0] + colVals[0];
        long hi = (long) rowVals[m - 1] + colVals[n - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = 0;
            int j = n - 1;
            for (int a : rowVals) {
                while (j >= 0 && (long) a + colVals[j] > mid) {
                    j--;
                }
                if (j < 0) {
                    break;
                }
                cnt += j + 1;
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
