class Solution {
    public int brightestPosition(int[][] lights) {
        TreeMap<Integer, Integer> events = new TreeMap<>();
        for (int[] light : lights) {
            int l = light[0] - light[1];
            int r = light[0] + light[1] + 1;
            events.merge(l, 1, Integer::sum);
            events.merge(r, -1, Integer::sum);
        }
        int cur = 0, best = 0, bestPos = 0;
        for (Map.Entry<Integer, Integer> e : events.entrySet()) {
            cur += e.getValue();
            if (cur > best) {
                best = cur;
                bestPos = e.getKey();
            }
        }
        return bestPos;
    }
}
