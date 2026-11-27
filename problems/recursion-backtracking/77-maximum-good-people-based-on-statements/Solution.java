class Solution {
    public int maximumGood(int[][] statements) {
        int n = statements.length;
        int[] mustGood = new int[n];
        int[] mustBad = new int[n];
        for (int i = 0; i < n; i++) {
            int mg = 0, mb = 0;
            for (int j = 0; j < n; j++) {
                if (statements[i][j] == 1) mg |= (1 << j);
                else if (statements[i][j] == 0) mb |= (1 << j);
            }
            mustGood[i] = mg;
            mustBad[i] = mb;
        }
        int[] best = new int[1];
        dfs(0, n, 0, 0, 0, 0, 0, mustGood, mustBad, best);
        return best[0];
    }

    private void dfs(int idx, int n, int curGood, int goodMask, int badMask, int reqGood, int reqBad,
                     int[] mustGood, int[] mustBad, int[] best) {
        if (curGood + (n - idx) <= best[0]) return;
        if (idx == n) {
            best[0] = curGood;
            return;
        }
        int bit = 1 << idx;
        if ((reqBad & bit) == 0) {
            int ng = goodMask | bit;
            int nrg = reqGood | mustGood[idx];
            int nrb = reqBad | mustBad[idx];
            if ((nrg & nrb) == 0 && (nrg & badMask) == 0 && (nrb & ng) == 0) {
                dfs(idx + 1, n, curGood + 1, ng, badMask, nrg, nrb, mustGood, mustBad, best);
            }
        }
        if ((reqGood & bit) == 0) {
            dfs(idx + 1, n, curGood, goodMask, badMask | bit, reqGood, reqBad, mustGood, mustBad, best);
        }
    }
}
