class Solution {
    public int maxDistance(int[][] grid) {
        int n = grid.length;
        Deque<int[]> q = new ArrayDeque<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) {
                    q.addLast(new int[]{r, c});
                }
            }
        }
        if (q.isEmpty() || q.size() == n * n) return -1;
        int dist = -1;
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        while (!q.isEmpty()) {
            dist++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.pollFirst();
                int r = cur[0], c = cur[1];
                for (int[] dir : dirs) {
                    int nr = r + dir[0], nc = c + dir[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                        grid[nr][nc] = 1;
                        q.addLast(new int[]{nr, nc});
                    }
                }
            }
        }
        return dist;
    }
}
