class Solution {
    public boolean containsNearAnagram(String s, String p, int k) {
        int n = s.length(), m = p.length();
        if (m > n) {
            return false;
        }
        if (k >= m) {
            return true;
        }
        int[] pFreq = new int[26];
        for (int i = 0; i < m; i++) {
            pFreq[p.charAt(i) - 'a']++;
        }
        int[] wFreq = new int[26];
        int deficit = m;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (wFreq[idx] < pFreq[idx]) {
                deficit--;
            }
            wFreq[idx]++;
            if (i >= m) {
                int out = s.charAt(i - m) - 'a';
                wFreq[out]--;
                if (wFreq[out] < pFreq[out]) {
                    deficit++;
                }
            }
            if (i >= m - 1 && deficit <= k) {
                return true;
            }
        }
        return false;
    }
}
