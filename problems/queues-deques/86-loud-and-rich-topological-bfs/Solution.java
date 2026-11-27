class Solution {
    public int[] loudAndRich(int[][] richer, int[] quiet) {
        int n = quiet.length;
        int[] inDegree = new int[n];
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] r : richer) {
            graph.get(r[0]).add(r[1]);
            inDegree[r[1]]++;
        }
        int[] ans = new int[n];
        for (int i = 0; i < n; i++) ans[i] = i;
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }
        while (!q.isEmpty()) {
            int node = q.poll();
            for (int nxt : graph.get(node)) {
                if (quiet[ans[node]] < quiet[ans[nxt]]) {
                    ans[nxt] = ans[node];
                }
                if (--inDegree[nxt] == 0) {
                    q.offer(nxt);
                }
            }
        }
        return ans;
    }
}
