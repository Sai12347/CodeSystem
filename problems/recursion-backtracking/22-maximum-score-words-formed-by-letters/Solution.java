class Solution {
    public int maxScoreWords(String[] words, char[] letters, int[] score) {
        int[] avail = new int[26];
        for (char ch : letters) avail[ch - 'a']++;
        int n = words.length;
        int[][] wCnt = new int[n][26];
        int[] wVal = new int[n];
        int m = 0;
        for (String w : words) {
            int[] cnt = new int[26];
            int val = 0;
            boolean ok = true;
            for (int i = 0; i < w.length(); i++) {
                int c = w.charAt(i) - 'a';
                cnt[c]++;
                if (cnt[c] > avail[c]) {
                    ok = false;
                    break;
                }
                val += score[c];
            }
            if (ok && val > 0) {
                wCnt[m] = cnt;
                wVal[m] = val;
                m++;
            }
        }
        int[] suf = new int[m + 1];
        for (int i = m - 1; i >= 0; i--) suf[i] = suf[i + 1] + wVal[i];
        int[] best = new int[1];
        dfs(wCnt, wVal, suf, avail, m, 0, 0, best);
        return best[0];
    }

    private void dfs(int[][] wCnt, int[] wVal, int[] suf, int[] avail, int m, int idx, int cur, int[] best) {
        if (cur > best[0]) best[0] = cur;
        if (idx == m || cur + suf[idx] <= best[0]) return;
        int[] cnt = wCnt[idx];
        boolean can = true;
        for (int c = 0; c < 26; c++) {
            if (cnt[c] > avail[c]) {
                can = false;
                break;
            }
        }
        if (can) {
            for (int c = 0; c < 26; c++) avail[c] -= cnt[c];
            dfs(wCnt, wVal, suf, avail, m, idx + 1, cur + wVal[idx], best);
            for (int c = 0; c < 26; c++) avail[c] += cnt[c];
        }
        dfs(wCnt, wVal, suf, avail, m, idx + 1, cur, best);
    }
}
