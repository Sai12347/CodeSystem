class Solution {
    public int kthSmallest(int[][] mat, int k) {
        int m = mat.length, n = mat[0].length;
        int lo = 0, hi = 0;
        for (int[] row : mat) {
            lo += row[0];
            hi += row[n - 1];
        }
        int base = lo;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (countLe(mat, 0, base, mid, k) >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }

    private int countLe(int[][] mat, int r, int cur, int limitSum, int rem) {
        if (r == mat.length) {
            return 1;
        }
        int total = countLe(mat, r + 1, cur, limitSum, rem);
        if (total >= rem) {
            return rem;
        }
        int[] row = mat[r];
        int baseR = row[0];
        for (int c = 1; c < row.length; c++) {
            int nxt = cur + row[c] - baseR;
            if (nxt > limitSum) {
                break;
            }
            total += countLe(mat, r + 1, nxt, limitSum, rem - total);
            if (total >= rem) {
                return rem;
            }
        }
        return total;
    }
}
