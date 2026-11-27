class Solution {
    public List<Integer> countSteppingNumbers(int low, int high) {
        List<Integer> res = new ArrayList<>();
        if (low == 0) res.add(0);
        ArrayDeque<Long> q = new ArrayDeque<>();
        for (long d = 1; d <= 9; d++) q.add(d);
        while (!q.isEmpty()) {
            long cur = q.poll();
            if (cur > high) continue;
            if (cur >= low) res.add((int) cur);
            long last = cur % 10;
            if (last > 0) {
                long nxt = cur * 10 + (last - 1);
                if (nxt <= high) q.add(nxt);
            }
            if (last < 9) {
                long nxt = cur * 10 + (last + 1);
                if (nxt <= high) q.add(nxt);
            }
        }
        return res;
    }
}
