class Solution {
    public int maxPerformance(int n, int[] speed, int[] efficiency, int k) {
        int MOD = 1_000_000_007;
        int[][] eng = new int[n][2];
        for (int i = 0; i < n; i++) {
            eng[i][0] = efficiency[i];
            eng[i][1] = speed[i];
        }
        Arrays.sort(eng, (a, b) -> Integer.compare(b[0], a[0]));
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        long speedSum = 0;
        long best = 0;
        for (int[] e : eng) {
            if (minHeap.size() == k) {
                speedSum -= minHeap.poll();
            }
            minHeap.offer(e[1]);
            speedSum += e[1];
            long perf = speedSum * (long) e[0];
            if (perf > best) {
                best = perf;
            }
        }
        return (int) (best % MOD);
    }
}
