class Solution {
    public int maximumBobPoints(int numArrows, int[] aliceArrows) {
        int[] best = new int[1];
        dfs(aliceArrows, 11, numArrows, 0, best);
        return best[0];
    }

    private void dfs(int[] alice, int sec, int rem, int pts, int[] best) {
        if (pts > best[0]) best[0] = pts;
        if (sec == 0 || pts + sec * (sec + 1) / 2 <= best[0]) return;
        int need = alice[sec] + 1;
        if (rem >= need) {
            dfs(alice, sec - 1, rem - need, pts + sec, best);
        }
        dfs(alice, sec - 1, rem, pts, best);
    }
}
