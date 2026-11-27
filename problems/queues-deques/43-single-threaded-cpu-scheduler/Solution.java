class Solution {
    public int[] getOrder(int[][] tasks) {
        int n = tasks.length;
        int[][] indexed = new int[n][3];
        for (int i = 0; i < n; i++) {
            indexed[i][0] = tasks[i][0];
            indexed[i][1] = tasks[i][1];
            indexed[i][2] = i;
        }
        Arrays.sort(indexed, (a, b) -> Integer.compare(a[0], b[0]));
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) return Integer.compare(a[0], b[0]);
            return Integer.compare(a[1], b[1]);
        });
        int[] res = new int[n];
        int resIdx = 0, i = 0;
        long curTime = 0;
        while (resIdx < n) {
            if (pq.isEmpty() && curTime < indexed[i][0]) {
                curTime = indexed[i][0];
            }
            while (i < n && indexed[i][0] <= curTime) {
                pq.offer(new int[]{indexed[i][1], indexed[i][2]});
                i++;
            }
            int[] task = pq.poll();
            curTime += task[0];
            res[resIdx++] = task[1];
        }
        return res;
    }
}
