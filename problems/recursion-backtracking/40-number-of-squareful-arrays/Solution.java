class Solution {
    public int numSquarefulPerms(int[] nums) {
        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : nums) freq.merge(x, 1, Integer::sum);
        Map<Integer, List<Integer>> adj = new HashMap<>();
        for (int u : freq.keySet()) {
            List<Integer> list = new ArrayList<>();
            for (int v : freq.keySet()) {
                long s = (long) u + v;
                long r = (long) Math.sqrt(s);
                if (r * r == s) list.add(v);
            }
            adj.put(u, list);
        }
        int ans = 0;
        for (int u : freq.keySet()) {
            freq.put(u, freq.get(u) - 1);
            ans += dfs(u, n - 1, freq, adj);
            freq.put(u, freq.get(u) + 1);
        }
        return ans;
    }

    private int dfs(int last, int left, Map<Integer, Integer> freq, Map<Integer, List<Integer>> adj) {
        if (left == 0) return 1;
        int total = 0;
        for (int nxt : adj.get(last)) {
            int c = freq.get(nxt);
            if (c > 0) {
                freq.put(nxt, c - 1);
                total += dfs(nxt, left - 1, freq, adj);
                freq.put(nxt, c);
            }
        }
        return total;
    }
}
