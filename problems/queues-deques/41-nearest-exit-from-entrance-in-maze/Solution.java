class Solution {
    public int nearestExit(char[][] maze, int[] entrance) {
        int m = maze.length, n = maze[0].length;
        int er = entrance[0], ec = entrance[1];
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[m][n];
        q.offer(new int[]{er, ec, 0});
        seen[er][ec] = true;
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1], d = cur[2];
            if ((r == 0 || r == m - 1 || c == 0 || c == n - 1) && (r != er || c != ec)) {
                return d;
            }
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && maze[nr][nc] == '.' && !seen[nr][nc]) {
                    seen[nr][nc] = true;
                    q.offer(new int[]{nr, nc, d + 1});
                }
            }
        }
        return -1;
    }
}
