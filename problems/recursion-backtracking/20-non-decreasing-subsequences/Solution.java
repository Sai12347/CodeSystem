class Solution {
    public List<List<Integer>> findSubsequences(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        dfs(nums, 0, path, res);
        return res;
    }

    private void dfs(int[] nums, int start, List<Integer> path, List<List<Integer>> res) {
        if (path.size() >= 2) {
            res.add(new ArrayList<>(path));
        }
        Set<Integer> used = new HashSet<>();
        for (int i = start; i < nums.length; i++) {
            int v = nums[i];
            if (used.contains(v)) continue;
            if (!path.isEmpty() && v < path.get(path.size() - 1)) continue;
            used.add(v);
            path.add(v);
            dfs(nums, i + 1, path, res);
            path.remove(path.size() - 1);
        }
    }
}
