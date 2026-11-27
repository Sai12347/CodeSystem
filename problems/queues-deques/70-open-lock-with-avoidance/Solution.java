class Solution {
    public int minMovesToTargetLock(int[] start, int[] target, int[][] forbidden) {
        int sVal = start[0] * 100 + start[1] * 10 + start[2];
        int tVal = target[0] * 100 + target[1] * 10 + target[2];
        boolean[] blocked = new boolean[1000];
        for (int[] f : forbidden) {
            blocked[f[0] * 100 + f[1] * 10 + f[2]] = true;
        }
        if (blocked[sVal] || blocked[tVal]) return -1;
        if (sVal == tVal) return 0;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[] seen = new boolean[1000];
        q.offer(new int[]{sVal, 0});
        seen[sVal] = true;
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int v = cur[0], d = cur[1];
            if (v == tVal) return d;
            int d0 = v / 100, d1 = (v / 10) % 10, d2 = v % 10;
            int[] digits = {d0, d1, d2};
            for (int i = 0; i < 3; i++) {
                int orig = digits[i];
                for (int delta : new int[]{-1, 1}) {
                    digits[i] = (orig + delta + 10) % 10;
                    int nxtVal = digits[0] * 100 + digits[1] * 10 + digits[2];
                    if (!blocked[nxtVal] && !seen[nxtVal]) {
                        seen[nxtVal] = true;
                        q.offer(new int[]{nxtVal, d + 1});
                    }
                }
                digits[i] = orig;
            }
        }
        return -1;
    }
}
