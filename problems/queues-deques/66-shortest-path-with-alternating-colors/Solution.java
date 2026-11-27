class Solution {
    public int[] shortestAlternatingPaths(int n, int[][] redEdges, int[][] blueEdges) {
        List<List<Integer>> red = new ArrayList<>();
        List<List<Integer>> blue = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            red.add(new ArrayList<>());
            blue.add(new ArrayList<>());
        }
        for (int[] e : redEdges) red.get(e[0]).add(e[1]);
        for (int[] e : blueEdges) blue.get(e[0]).add(e[1]);

        int[] ans = new int[n];
        Arrays.fill(ans, -1);
        boolean[][] seen = new boolean[n][2];
        Queue<int[]> q = new ArrayDeque<>();
        q.offer(new int[]{0, 0, 0});
        q.offer(new int[]{0, 1, 0});
        seen[0][0] = true;
        seen[0][1] = true;

        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int node = cur[0], color = cur[1], d = cur[2];
            if (ans[node] == -1) ans[node] = d;
            int nxtColor = 1 - color;
            List<Integer> nbrs = nxtColor == 1 ? blue.get(node) : red.get(node);
            for (int nxt : nbrs) {
                if (!seen[nxt][nxtColor]) {
                    seen[nxt][nxtColor] = true;
                    q.offer(new int[]{nxt, nxtColor, d + 1});
                }
            }
        }
        return ans;
    }
}
