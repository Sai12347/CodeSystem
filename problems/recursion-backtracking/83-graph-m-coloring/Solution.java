class Solution {
    public boolean canColorGraph(int n, int[][] edges, int m) {
        if (m >= n || edges.length == 0) return true;
        if (m == 1) return false;
        int[][] adj = new int[n][];
        int[] deg = new int[n];
        for (int[] e : edges) {
            deg[e[0]]++;
            deg[e[1]]++;
        }
        for (int i = 0; i < n; i++) adj[i] = new int[deg[i]];
        int[] ptr = new int[n];
        for (int[] e : edges) {
            adj[e[0]][ptr[e[0]]++] = e[1];
            adj[e[1]][ptr[e[1]]++] = e[0];
        }
        int[] color = new int[n];
        Arrays.fill(color, -1);
        int[] usedMask = new int[n];
        return dfs(0, 0, n, m, adj, deg, color, usedMask);
    }

    private boolean dfs(int colored, int maxUsed, int n, int m, int[][] adj, int[] deg, int[] color, int[] usedMask) {
        if (colored == n) return true;
        int bestU = -1, bestSat = -1, bestDeg = -1;
        for (int u = 0; u < n; u++) {
            if (color[u] == -1) {
                int sat = Integer.bitCount(usedMask[u]);
                if (sat >= m) return false;
                if (sat > bestSat || (sat == bestSat && deg[u] > bestDeg)) {
                    bestSat = sat;
                    bestDeg = deg[u];
                    bestU = u;
                }
            }
        }
        int limit = Math.min(m, maxUsed + 1);
        int[] changed = new int[adj[bestU].length];
        for (int c = 0; c < limit; c++) {
            int bit = 1 << c;
            if ((usedMask[bestU] & bit) != 0) continue;
            color[bestU] = c;
            int chLen = 0;
            boolean ok = true;
            for (int nb : adj[bestU]) {
                if (color[nb] == -1 && (usedMask[nb] & bit) == 0) {
                    usedMask[nb] |= bit;
                    changed[chLen++] = nb;
                    if (Integer.bitCount(usedMask[nb]) == m) {
                        ok = false;
                        break;
                    }
                }
            }
            if (ok && dfs(colored + 1, Math.max(maxUsed, c + 1), n, m, adj, deg, color, usedMask)) {
                return true;
            }
            for (int i = 0; i < chLen; i++) usedMask[changed[i]] ^= bit;
            color[bestU] = -1;
        }
        return false;
    }
}
