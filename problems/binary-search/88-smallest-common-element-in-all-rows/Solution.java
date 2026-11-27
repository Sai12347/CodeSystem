class Solution {
    public int smallestCommonElement(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        if (m == 1) {
            return mat[0][0];
        }
        for (int x : mat[0]) {
            boolean foundAll = true;
            for (int r = 1; r < m; r++) {
                int[] row = mat[r];
                int lo = 0, hi = n - 1;
                boolean found = false;
                while (lo <= hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] == x) {
                        found = true;
                        break;
                    } else if (row[mid] < x) {
                        lo = mid + 1;
                    } else {
                        hi = mid - 1;
                    }
                }
                if (!found) {
                    foundAll = false;
                    break;
                }
            }
            if (foundAll) {
                return x;
            }
        }
        return -1;
    }
}
