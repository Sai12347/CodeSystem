class Solution {
    public int getMaximumGold(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] compId = new int[m][n];
        for (int[] row : compId) Arrays.fill(row, -1);
        List<Integer> compSum = new ArrayList<>();
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] > 0 && compId[r][c] == -1) {
                    int cid = compSum.size();
                    ArrayDeque<int[]> q = new ArrayDeque<>();
                    q.add(new int[]{r, c});
                    compId[r][c] = cid;
                    int s = 0;
                    while (!q.isEmpty()) {
                        int[] cur = q.poll();
                        s += grid[cur[0]][cur[1]];
                        for (int d = 0; d < 4; d++) {
                            int nx = cur[0] + dr[d], ny = cur[1] + dc[d];
                            if (nx >= 0 && nx < m && ny >= 0 && ny < n && grid[nx][ny] > 0 && compId[nx][ny] == -1) {
                                compId[nx][ny] = cid;
                                q.add(new int[]{nx, ny});
                            }
                        }
                    }
                    compSum.add(s);
                }
            }
        }
        if (compSum.isEmpty()) return 0;
        int maxPossible = 0;
        for (int s : compSum) maxPossible = Math.max(maxPossible, s);
        int[] best = new int[1];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] > 0) {
                    int cap = compSum.get(compId[r][c]);
                    if (cap > best[0]) {
                        dfs(grid, r, c, 0, cap, m, n, best);
                        if (best[0] == maxPossible) return best[0];
                    }
                }
            }
        }
        return best[0];
    }

    private void dfs(int[][] grid, int r, int c, int cur, int cap, int m, int n, int[] best) {
        int val = grid[r][c];
        cur += val;
        if (cur > best[0]) best[0] = cur;
        if (best[0] == cap) return;
        grid[r][c] = 0;
        if (r > 0 && grid[r - 1][c] > 0) dfs(grid, r - 1, c, cur, cap, m, n, best);
        if (r + 1 < m && grid[r + 1][c] > 0 && best[0] < cap) dfs(grid, r + 1, c, cur, cap, m, n, best);
        if (c > 0 && grid[r][c - 1] > 0 && best[0] < cap) dfs(grid, r, c - 1, cur, cap, m, n, best);
        if (c + 1 < n && grid[r][c + 1] > 0 && best[0] < cap) dfs(grid, r, c + 1, cur, cap, m, n, best);
        grid[r][c] = val;
    }
}
