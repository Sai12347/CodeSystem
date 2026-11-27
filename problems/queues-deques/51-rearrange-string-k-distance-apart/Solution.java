class Solution {
    public boolean canRearrangeStringKDistance(String s, int k) {
        if (k <= 1) return true;
        Map<Character, Integer> counts = new HashMap<>();
        for (char c : s.toCharArray()) counts.put(c, counts.getOrDefault(c, 0) + 1);
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        for (Map.Entry<Character, Integer> e : counts.entrySet()) {
            pq.offer(new int[]{e.getValue(), e.getKey()});
        }
        Queue<int[]> waitQ = new ArrayDeque<>();
        int placed = 0;
        int n = s.length();
        while (!pq.isEmpty() || !waitQ.isEmpty()) {
            if (!waitQ.isEmpty() && placed - waitQ.peek()[2] >= k) {
                int[] ready = waitQ.poll();
                pq.offer(new int[]{ready[0], ready[1]});
            }
            if (pq.isEmpty()) return false;
            int[] cur = pq.poll();
            placed++;
            if (cur[0] > 1) {
                waitQ.offer(new int[]{cur[0] - 1, cur[1], placed});
            }
        }
        return placed == n;
    }
}
