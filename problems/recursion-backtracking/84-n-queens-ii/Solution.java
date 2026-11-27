class Solution {
    public int totalNQueens(int n) {
        int allMask = (1 << n) - 1;
        return dfs(0, 0, 0, allMask);
    }

    private int dfs(int cols, int d1, int d2, int allMask) {
        if (cols == allMask) return 1;
        int count = 0;
        int avail = allMask & ~(cols | d1 | d2);
        while (avail != 0) {
            int bit = avail & -avail;
            avail ^= bit;
            count += dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >>> 1, allMask);
        }
        return count;
    }
}
