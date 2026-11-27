class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        int[] inDegree = new int[numCourses];
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        for (int[] p : prerequisites) {
            graph.get(p[1]).add(p[0]);
            inDegree[p[0]]++;
        }
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        for (int i = 0; i < numCourses; i++) {
            if (inDegree[i] == 0) pq.offer(i);
        }
        int[] order = new int[numCourses];
        int idx = 0;
        while (!pq.isEmpty()) {
            int node = pq.poll();
            order[idx++] = node;
            for (int nxt : graph.get(node)) {
                if (--inDegree[nxt] == 0) {
                    pq.offer(nxt);
                }
            }
        }
        return idx == numCourses ? order : new int[0];
    }
}
