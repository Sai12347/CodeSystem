class Solution {
    public int minKnightMoves(int x, int y) {
        x = Math.abs(x);
        y = Math.abs(y);
        Queue<int[]> q = new ArrayDeque<>();
        Set<Long> seen = new HashSet<>();
        q.offer(new int[]{0, 0, 0});
        seen.add(0L);
        int[][] dirs = {{1,2},{2,1},{2,-1},{1,-2},{-1,-2},{-2,-1},{-2,1},{-1,2}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int cx = cur[0], cy = cur[1], d = cur[2];
            if (cx == x && cy == y) return d;
            for (int[] dir : dirs) {
                int nx = cx + dir[0], ny = cy + dir[1];
                if (nx >= -2 && ny >= -2 && nx <= x + 4 && ny <= y + 4) {
                    long key = (((long)(nx + 500)) << 32) | ((long)(ny + 500) & 0xFFFFFFFFL);
                    if (seen.add(key)) {
                        q.offer(new int[]{nx, ny, d + 1});
                    }
                }
            }
        }
        return -1;
    }
}
