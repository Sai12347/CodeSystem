class Solution {
    public int minimumJumps(int[] forbidden, int a, int b, int x) {
        Set<Integer> blocked = new HashSet<>();
        int maxF = 0;
        for (int v : forbidden) {
            blocked.add(v);
            maxF = Math.max(maxF, v);
        }
        int limit = Math.max(maxF + a + b, x + b) + 500;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[limit + 1][2];
        q.offer(new int[]{0, 0, 0});
        seen[0][0] = true;
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int pos = cur[0], steps = cur[1], back = cur[2];
            if (pos == x) return steps;
            int fwd = pos + a;
            if (fwd <= limit && !blocked.contains(fwd) && !seen[fwd][0]) {
                seen[fwd][0] = true;
                q.offer(new int[]{fwd, steps + 1, 0});
            }
            if (back == 0) {
                int bwd = pos - b;
                if (bwd >= 0 && !blocked.contains(bwd) && !seen[bwd][1]) {
                    seen[bwd][1] = true;
                    q.offer(new int[]{bwd, steps + 1, 1});
                }
            }
        }
        return -1;
    }
}
