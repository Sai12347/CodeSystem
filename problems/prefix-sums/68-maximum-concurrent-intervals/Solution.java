class Solution {
    public int maxConcurrentIntervals(int[][] intervals) {
        TreeMap<Integer, Integer> events = new TreeMap<>();
        for (int[] iv : intervals) {
            events.merge(iv[0], 1, Integer::sum);
            events.merge(iv[1], -1, Integer::sum);
        }
        int cur = 0, best = 0;
        for (int delta : events.values()) {
            cur += delta;
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
