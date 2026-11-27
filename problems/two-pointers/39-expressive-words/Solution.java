class Solution {
    public int expressiveWords(String s, String[] words) {
        int ans = 0;
        for (String w : words) {
            if (isStretchy(s, w)) ans++;
        }
        return ans;
    }

    private boolean isStretchy(String s, String w) {
        int i = 0, j = 0;
        int n = s.length(), m = w.length();
        while (i < n && j < m) {
            if (s.charAt(i) != w.charAt(j)) return false;
            int i0 = i;
            while (i < n && s.charAt(i) == s.charAt(i0)) i++;
            int j0 = j;
            while (j < m && w.charAt(j) == w.charAt(j0)) j++;
            int c1 = i - i0, c2 = j - j0;
            if (c1 < c2 || (c1 > c2 && c1 < 3)) return false;
        }
        return i == n && j == m;
    }
}
