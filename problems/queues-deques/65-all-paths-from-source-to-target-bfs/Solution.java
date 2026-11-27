class Solution {
    public List<List<Integer>> allPathsSourceTarget(int[][] graph) {
        int n = graph.length;
        List<List<Integer>> res = new ArrayList<>();
        Queue<List<Integer>> q = new ArrayDeque<>();
        q.offer(Collections.singletonList(0));
        while (!q.isEmpty()) {
            List<Integer> path = q.poll();
            int node = path.get(path.size() - 1);
            if (node == n - 1) {
                res.add(path);
            } else {
                for (int nxt : graph[node]) {
                    List<Integer> nxtPath = new ArrayList<>(path);
                    nxtPath.add(nxt);
                    q.offer(nxtPath);
                }
            }
        }
        return res;
    }
}
