class Solution {
    public boolean hasGridHamiltonianPath(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] idMap = new int[m][n];
        for (int[] row : idMap) Arrays.fill(row, -1);
        int total = 0, evenCnt = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) {
                    idMap[r][c] = total++;
                    if (((r + c) & 1) == 0) evenCnt++;
                }
            }
        }
        if (total == 1) return true;
        if (evenCnt != (total + 1) / 2) return false;

        int[][] adj = new int[total][];
        int[] deg = new int[total];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int u = idMap[r][c];
                if (u == -1) continue;
                int[] tmp = new int[4];
                int k = 0;
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d], nc = c + dc[d];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && idMap[nr][nc] != -1) {
                        tmp[k++] = idMap[nr][nc];
                    }
                }
                adj[u] = Arrays.copyOf(tmp, k);
                deg[u] = k;
            }
        }
        boolean[] seen = new boolean[total];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        seen[0] = true;
        q.add(0);
        int reached = 0;
        while (!q.isEmpty()) {
            int u = q.poll();
            reached++;
            for (int v : adj[u]) {
                if (!seen[v]) {
                    seen[v] = true;
                    q.add(v);
                }
            }
        }
        if (reached != total) return false;

        boolean[] visited = new boolean[total];
        visited[0] = true;
        for (int w : adj[0]) deg[w]--;
        if (total >= 3) {
            for (int u = 0; u < total; u++) {
                if (!visited[u] && deg[u] == 0) return false;
            }
        }
        return dfs(0, 1, total, adj, deg, visited);
    }

    private boolean dfs(int u, int count, int total, int[][] adj, int[] deg, boolean[] visited) {
        if (count == total) return true;
        for (int v : adj[u]) {
            if (!visited[v]) {
                visited[v] = true;
                boolean dead = false;
                for (int w : adj[v]) {
                    if (!visited[w]) {
                        deg[w]--;
                        if (deg[w] == 0) dead = true;
                    }
                }
                if (count + 1 == total) return true;
                if (!(dead && count + 1 <= total - 2)) {
                    if (dfs(v, count + 1, total, adj, deg, visited)) return true;
                }
                for (int w : adj[v]) {
                    if (!visited[w]) deg[w]++;
                }
                visited[v] = false;
            }
        }
        return false;
    }
}
