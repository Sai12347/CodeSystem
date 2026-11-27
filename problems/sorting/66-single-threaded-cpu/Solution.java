class Solution {
    public int[] getOrder(int[][] tasks) {
        int n = tasks.length;
        int[][] indexed = new int[n][3];
        for (int i = 0; i < n; i++) {
            indexed[i][0] = tasks[i][0];
            indexed[i][1] = tasks[i][1];
            indexed[i][2] = i;
        }
        Arrays.sort(indexed, (a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(a[0], b[0]);
            }
            return Integer.compare(a[2], b[2]);
        });
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(a[0], b[0]);
            }
            return Integer.compare(a[1], b[1]);
        });
        int[] res = new int[n];
        long t = 0;
        int i = 0, out = 0;
        while (i < n || !pq.isEmpty()) {
            if (pq.isEmpty() && t < indexed[i][0]) {
                t = indexed[i][0];
            }
            while (i < n && indexed[i][0] <= t) {
                pq.offer(new int[]{indexed[i][1], indexed[i][2]});
                i++;
            }
            int[] top = pq.poll();
            res[out++] = top[1];
            t += top[0];
        }
        return res;
    }
}
