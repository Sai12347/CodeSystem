class Solution {
    public boolean hasOpenKnightsTour(int rows, int cols, int startRow, int startCol) {
        int total = rows * cols;
        if (total == 1) return true;
        if (total % 2 == 1 && (startRow + startCol) % 2 == 1) return false;

        int[][] moves = {{-2,-1},{-2,1},{-1,-2},{-1,2},{1,-2},{1,2},{2,-1},{2,1}};
        int[][] adj = new int[total][];
        int[] deg = new int[total];
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                int u = r * cols + c;
                int[] tmp = new int[8];
                int k = 0;
                for (int[] mv : moves) {
                    int nr = r + mv[0], nc = c + mv[1];
                    if (nr >= 0 && nr < rows && nc >= 0 && nc < cols) {
                        tmp[k++] = nr * cols + nc;
                    }
                }
                adj[u] = Arrays.copyOf(tmp, k);
                deg[u] = k;
                if (k == 0) return false;
            }
        }
        int start = startRow * cols + startCol;
        boolean[] visited = new boolean[total];
        visited[start] = true;
        for (int w : adj[start]) deg[w]--;
        if (total >= 3) {
            for (int u = 0; u < total; u++) {
                if (!visited[u] && deg[u] == 0) return false;
            }
        }
        return dfs(start, 1, total, adj, deg, visited);
    }

    private boolean dfs(int u, int count, int total, int[][] adj, int[] deg, boolean[] visited) {
        if (count == total) return true;
        int[] cands = new int[adj[u].length];
        int k = 0;
        for (int v : adj[u]) {
            if (!visited[v]) cands[k++] = v;
        }
        // Insertion sort by deg[v] (Warnsdorff heuristic)
        for (int i = 1; i < k; i++) {
            int cur = cands[i], key = deg[cur], j = i - 1;
            while (j >= 0 && deg[cands[j]] > key) {
                cands[j + 1] = cands[j];
                j--;
            }
            cands[j + 1] = cur;
        }
        for (int i = 0; i < k; i++) {
            int v = cands[i];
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
        return false;
    }
}
