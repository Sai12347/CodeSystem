class Solution {
    public List<List<Integer>> combine(int n, int k) {
        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>(k);
        dfs(1, n, k, path, res);
        return res;
    }
    private void dfs(int start, int n, int k, List<Integer> path, List<List<Integer>> res) {
        int need = k - path.size();
        if (need == 0) {
            res.add(new ArrayList<>(path));
            return;
        }
        int limit = n - need + 1;
        for (int num = start; num <= limit; num++) {
            path.add(num);
            dfs(num + 1, n, k, path, res);
            path.remove(path.size() - 1);
        }
    }
}
