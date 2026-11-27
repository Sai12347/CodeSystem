class Solution {
    public int minimumScore(String s, String t) {
        int n = s.length(), m = t.length();
        int[] suf = new int[n + 1];
        suf[n] = m;
        int j = m - 1;
        for (int i = n - 1; i >= 0; i--) {
            if (j >= 0 && s.charAt(i) == t.charAt(j)) {
                j--;
            }
            suf[i] = j + 1;
        }
        int ans = suf[0];
        if (ans == 0) return 0;
        j = 0;
        for (int i = 0; i < n; i++) {
            if (j < m && s.charAt(i) == t.charAt(j)) {
                j++;
            }
            int gap = suf[i + 1] - j;
            if (gap <= 0) return 0;
            if (gap < ans) ans = gap;
        }
        return ans;
    }
}
