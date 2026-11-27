class Solution {
    public int minimumSemesters(int n, int[][] relations) {
        int[] inDegree = new int[n + 1];
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) graph.add(new ArrayList<>());
        for (int[] r : relations) {
            graph.get(r[0]).add(r[1]);
            inDegree[r[1]]++;
        }
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 1; i <= n; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }
        int semesters = 0, taken = 0;
        while (!q.isEmpty()) {
            semesters++;
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                int node = q.poll();
                taken++;
                for (int nxt : graph.get(node)) {
                    if (--inDegree[nxt] == 0) {
                        q.offer(nxt);
                    }
                }
            }
        }
        return taken == n ? semesters : -1;
    }
}
