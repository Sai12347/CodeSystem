class Solution {
    public int minReplacementsForAnagram(String s, String p) {
        int n = s.length(), m = p.length();
        int[] pFreq = new int[26];
        for (int i = 0; i < m; i++) {
            pFreq[p.charAt(i) - 'a']++;
        }
        int[] wFreq = new int[26];
        int deficit = m;
        int ans = m;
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
            if (i >= m - 1 && deficit < ans) {
                ans = deficit;
            }
        }
        return ans;
    }
}
