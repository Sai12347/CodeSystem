class Solution {
    public int maximumLengthSpecialThrice(String s) {
        int[][] top3 = new int[26][3];
        int n = s.length();
        int i = 0;
        while (i < n) {
            int j = i;
            char ch = s.charAt(i);
            while (j < n && s.charAt(j) == ch) {
                j++;
            }
            int run = j - i;
            int[] t = top3[ch - 'a'];
            if (run > t[0]) {
                t[2] = t[1];
                t[1] = t[0];
                t[0] = run;
            } else if (run > t[1]) {
                t[2] = t[1];
                t[1] = run;
            } else if (run > t[2]) {
                t[2] = run;
            }
            i = j;
        }
        int ans = 0;
        for (int c = 0; c < 26; c++) {
            int r1 = top3[c][0], r2 = top3[c][1], r3 = top3[c][2];
            int cand = Math.max(r1 - 2, Math.max(Math.min(r1 - 1, r2), r3));
            if (cand > ans) {
                ans = cand;
            }
        }
        return ans > 0 ? ans : -1;
    }
}
