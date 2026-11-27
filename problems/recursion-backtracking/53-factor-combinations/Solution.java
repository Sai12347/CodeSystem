class Solution {
    public List<List<Integer>> getFactors(int n) {
        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        dfs(2, n, path, res);
        return res;
    }
    private void dfs(int start, int rem, List<Integer> path, List<List<Integer>> res) {
        for (int f = start; f * f <= rem; f++) {
            if (rem % f == 0) {
                path.add(f);
                List<Integer> leaf = new ArrayList<>(path);
                leaf.add(rem / f);
                res.add(leaf);
                dfs(f, rem / f, path, res);
                path.remove(path.size() - 1);
            }
        }
    }
}
