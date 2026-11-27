class Solution {
    public int[] assignTasks(int[] servers, int[] tasks) {
        int n = servers.length;
        int m = tasks.length;
        PriorityQueue<int[]> free = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(a[0], b[0]);
            }
            return Integer.compare(a[1], b[1]);
        });
        for (int i = 0; i < n; i++) {
            free.offer(new int[]{servers[i], i});
        }
        PriorityQueue<long[]> busy = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Long.compare(a[0], b[0]);
            }
            if (a[1] != b[1]) {
                return Long.compare(a[1], b[1]);
            }
            return Long.compare(a[2], b[2]);
        });
        int[] ans = new int[m];
        long t = 0;
        for (int j = 0; j < m; j++) {
            if (j > t) {
                t = j;
            }
            if (free.isEmpty() && busy.peek()[0] > t) {
                t = busy.peek()[0];
            }
            while (!busy.isEmpty() && busy.peek()[0] <= t) {
                long[] b = busy.poll();
                free.offer(new int[]{(int) b[1], (int) b[2]});
            }
            int[] s = free.poll();
            ans[j] = s[1];
            busy.offer(new long[]{t + tasks[j], s[0], s[1]});
        }
        return ans;
    }
}
