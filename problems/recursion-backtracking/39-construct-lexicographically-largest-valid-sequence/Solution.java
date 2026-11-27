class Solution {
    public int[] constructDistancedSequence(int n) {
        int[] res = new int[2 * n - 1];
        boolean[] used = new boolean[n + 1];
        dfs(0, n, res, used);
        return res;
    }

    private boolean dfs(int idx, int n, int[] res, boolean[] used) {
        int len = res.length;
        while (idx < len && res[idx] != 0) idx++;
        if (idx == len) return true;
        for (int v = n; v >= 1; v--) {
            if (used[v]) continue;
            if (v == 1) {
                res[idx] = 1;
                used[1] = true;
                if (dfs(idx + 1, n, res, used)) return true;
                res[idx] = 0;
                used[1] = false;
            } else if (idx + v < len && res[idx + v] == 0) {
                res[idx] = v;
                res[idx + v] = v;
                used[v] = true;
                if (dfs(idx + 1, n, res, used)) return true;
                res[idx] = 0;
                res[idx + v] = 0;
                used[v] = false;
            }
        }
        return false;
    }
}
