class Solution {
    public int minKnightMovesWithObstacles(int n, int[] start, int[] target, int[][] obstacles) {
        int sr = start[0], sc = start[1];
        int tr = target[0], tc = target[1];
        if (sr == tr && sc == tc) return 0;
        boolean[][] blocked = new boolean[n][n];
        for (int[] obs : obstacles) {
            blocked[obs[0]][obs[1]] = true;
        }
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[n][n];
        q.offer(new int[]{sr, sc, 0});
        seen[sr][sc] = true;
        int[][] dirs = {{1,2},{2,1},{2,-1},{1,-2},{-1,-2},{-2,-1},{-2,1},{-1,2}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1], d = cur[2];
            if (r == tr && c == tc) return d;
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && !blocked[nr][nc] && !seen[nr][nc]) {
                    seen[nr][nc] = true;
                    q.offer(new int[]{nr, nc, d + 1});
                }
            }
        }
        return -1;
    }
}
