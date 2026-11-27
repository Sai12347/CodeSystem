class Solution {
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        long fuel = startFuel;
        int stops = 0;
        int n = stations.length;
        for (int i = 0; i <= n; i++) {
            int pos = (i < n) ? stations[i][0] : target;
            int cap = (i < n) ? stations[i][1] : 0;
            while (fuel < pos) {
                if (maxHeap.isEmpty()) {
                    return -1;
                }
                fuel += maxHeap.poll();
                stops++;
            }
            maxHeap.offer(cap);
        }
        return stops;
    }
}
