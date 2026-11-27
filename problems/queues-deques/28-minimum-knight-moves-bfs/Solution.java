class Solution {
    public int minKnightMoves(int x, int y) {
        int tx = Math.abs(x), ty = Math.abs(y);
        Deque<int[]> q = new ArrayDeque<>();
        q.addLast(new int[]{0, 0, 0});
        boolean[][] visited = new boolean[tx + 7][ty + 7];
        visited[2][2] = true;
        int[][] dirs = {{-2,-1},{-2,1},{-1,-2},{-1,2},{1,-2},{1,2},{2,-1},{2,1}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1], steps = cur[2];
            if (r == tx && c == ty) return steps;
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= -2 && nr <= tx + 2 && nc >= -2 && nc <= ty + 2) {
                    if (!visited[nr + 2][nc + 2]) {
                        visited[nr + 2][nc + 2] = true;
                        q.addLast(new int[]{nr, nc, steps + 1});
                    }
                }
            }
        }
        return -1;
    }
}
