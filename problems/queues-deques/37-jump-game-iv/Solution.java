class Solution {
    public int minJumps(int[] arr) {
        int n = arr.length;
        if (n <= 1) return 0;
        Map<Integer, List<Integer>> graph = new HashMap<>();
        for (int i = 0; i < n; i++) {
            graph.computeIfAbsent(arr[i], k -> new ArrayList<>()).add(i);
        }
        Queue<Integer> q = new ArrayDeque<>();
        boolean[] seen = new boolean[n];
        q.offer(0);
        seen[0] = true;
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                int idx = q.poll();
                if (idx == n - 1) return steps;
                List<Integer> same = graph.get(arr[idx]);
                if (same != null) {
                    for (int nxt : same) {
                        if (!seen[nxt]) {
                            seen[nxt] = true;
                            q.offer(nxt);
                        }
                    }
                    same.clear();
                }
                if (idx - 1 >= 0 && !seen[idx - 1]) {
                    seen[idx - 1] = true;
                    q.offer(idx - 1);
                }
                if (idx + 1 < n && !seen[idx + 1]) {
                    seen[idx + 1] = true;
                    q.offer(idx + 1);
                }
            }
            steps++;
        }
        return -1;
    }
}
