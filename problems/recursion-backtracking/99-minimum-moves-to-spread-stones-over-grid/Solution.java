class Solution {
    public int minimumMoves(int[][] grid) {
        List<int[]> zeros = new ArrayList<>();
        List<int[]> extras = new ArrayList<>();
        for (int r = 0; r < 3; r++) {
            for (int c = 0; c < 3; c++) {
                if (grid[r][c] == 0) zeros.add(new int[]{r, c});
                else if (grid[r][c] > 1) extras.add(new int[]{r, c, grid[r][c] - 1});
            }
        }
        int[][] zArr = zeros.toArray(new int[0][]);
        int[][] eArr = extras.toArray(new int[0][]);
        int[] best = {Integer.MAX_VALUE};
        dfs(0, 0, zArr, eArr, best);
        return best[0];
    }

    private void dfs(int idx, int cost, int[][] zeros, int[][] extras, int[] best) {
        if (cost >= best[0]) return;
        if (idx == zeros.length) {
            best[0] = cost;
            return;
        }
        int zr = zeros[idx][0], zc = zeros[idx][1];
        for (int[] ex : extras) {
            if (ex[2] > 0) {
                ex[2]--;
                dfs(idx + 1, cost + Math.abs(zr - ex[0]) + Math.abs(zc - ex[1]), zeros, extras, best);
                ex[2]++;
            }
        }
    }
}
