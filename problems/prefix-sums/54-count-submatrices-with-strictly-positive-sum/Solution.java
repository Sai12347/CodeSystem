class Solution {
    public int countPositiveSumSubmatrices(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int total = 0;
        long[] pref = new long[n + 1];
        long[] tmp = new long[n + 1];
        for (int r1 = 0; r1 < m; r1++) {
            long[] col = new long[n];
            for (int r2 = r1; r2 < m; r2++) {
                pref[0] = 0;
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                    pref[c + 1] = pref[c] + col[c];
                }
                total += countPairs(pref, tmp, 0, n);
            }
        }
        return total;
    }
    private int countPairs(long[] arr, long[] tmp, int lo, int hi) {
        if (lo >= hi) {
            return 0;
        }
        int mid = (lo + hi) >>> 1;
        int cnt = countPairs(arr, tmp, lo, mid) + countPairs(arr, tmp, mid + 1, hi);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid && j <= hi) {
            if (arr[i] < arr[j]) {
                cnt += hi - j + 1;
                tmp[k++] = arr[i++];
            } else {
                tmp[k++] = arr[j++];
            }
        }
        while (i <= mid) {
            tmp[k++] = arr[i++];
        }
        while (j <= hi) {
            tmp[k++] = arr[j++];
        }
        System.arraycopy(tmp, lo, arr, lo, hi - lo + 1);
        return cnt;
    }
}
