class Solution {
    public int[] platesBetweenCandles(String s, int[][] queries) {
        int n = s.length();
        int[] pref = new int[n + 1];
        int[] prevC = new int[n];
        int last = -1;
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            pref[i + 1] = pref[i] + (ch == '*' ? 1 : 0);
            if (ch == '|') {
                last = i;
            }
            prevC[i] = last;
        }
        int[] nextC = new int[n];
        int nxt = -1;
        for (int i = n - 1; i >= 0; i--) {
            if (s.charAt(i) == '|') {
                nxt = i;
            }
            nextC[i] = nxt;
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int lc = nextC[queries[i][0]];
            int rc = prevC[queries[i][1]];
            if (lc != -1 && rc != -1 && lc < rc) {
                ans[i] = pref[rc] - pref[lc];
            }
        }
        return ans;
    }
}
