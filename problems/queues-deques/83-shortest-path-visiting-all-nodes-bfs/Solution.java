class Solution {
    public int shortestPathLength(int[][] graph) {
        int n = graph.length;
        if (n <= 1) return 0;
        int target = (1 << n) - 1;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[n][1 << n];
        for (int i = 0; i < n; i++) {
            int mask = 1 << i;
            q.offer(new int[]{i, mask, 0});
            seen[i][mask] = true;
        }
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int node = cur[0], mask = cur[1], d = cur[2];
            if (mask == target) return d;
            for (int nxt : graph[node]) {
                int nxtMask = mask | (1 << nxt);
                if (!seen[nxt][nxtMask]) {
                    seen[nxt][nxtMask] = true;
                    q.offer(new int[]{nxt, nxtMask, d + 1});
                }
            }
        }
        return 0;
    }
}
