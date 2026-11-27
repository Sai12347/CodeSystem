class Solution {
    public int senateActionsCount(String senate) {
        int n = senate.length();
        Deque<Integer> rQ = new ArrayDeque<>();
        Deque<Integer> dQ = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (senate.charAt(i) == 'R') rQ.addLast(i);
            else dQ.addLast(i);
        }
        int actions = 0;
        int currN = n;
        while (!rQ.isEmpty() && !dQ.isEmpty()) {
            int r = rQ.pollFirst();
            int d = dQ.pollFirst();
            actions++;
            if (r < d) {
                rQ.addLast(r + currN);
            } else {
                dQ.addLast(d + currN);
            }
        }
        return actions;
    }
}
