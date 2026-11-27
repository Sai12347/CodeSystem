class Solution {
    public String smallestWindowCharSet(String s, String req) {
        boolean[] need = new boolean[26];
        for (int i = 0; i < req.length(); i++) {
            need[req.charAt(i) - 'a'] = true;
        }
        int[] have = new int[26];
        int missing = req.length();
        int left = 0;
        int n = s.length();
        int bestLen = n + 1;
        int bestStart = 0;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            if (need[idx] && have[idx] == 0) {
                missing--;
            }
            have[idx]++;
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                int lidx = s.charAt(left++) - 'a';
                have[lidx]--;
                if (need[lidx] && have[lidx] == 0) {
                    missing++;
                }
            }
        }
        return bestLen > n ? "" : s.substring(bestStart, bestStart + bestLen);
    }
}
