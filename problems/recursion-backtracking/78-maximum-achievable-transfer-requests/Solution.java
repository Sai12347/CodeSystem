class Solution {
    public int maximumRequests(int n, int[][] requests) {
        int base = 0;
        List<int[]> rem = new ArrayList<>();
        for (int[] req : requests) {
            if (req[0] == req[1]) base++;
            else rem.add(req);
        }
        int m = rem.size();
        int[][] arr = rem.toArray(new int[0][]);
        int[] delta = new int[n];
        int[] best = new int[1];
        dfs(0, m, 0, 0, arr, delta, best);
        return base + best[0];
    }

    private void dfs(int idx, int m, int chosen, int absSum, int[][] arr, int[] delta, int[] best) {
        int left = m - idx;
        if (chosen + left <= best[0] || absSum > 2 * left) return;
        if (idx == m) {
            if (absSum == 0 && chosen > best[0]) best[0] = chosen;
            return;
        }
        int u = arr[idx][0], v = arr[idx][1];
        int du = delta[u], dv = delta[v];
        int newAbs = absSum - Math.abs(du) - Math.abs(dv) + Math.abs(du - 1) + Math.abs(dv + 1);
        delta[u] = du - 1;
        delta[v] = dv + 1;
        dfs(idx + 1, m, chosen + 1, newAbs, arr, delta, best);
        delta[u] = du;
        delta[v] = dv;
        dfs(idx + 1, m, chosen, absSum, arr, delta, best);
    }
}
