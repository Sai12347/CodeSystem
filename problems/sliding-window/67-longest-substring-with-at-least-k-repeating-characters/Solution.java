class Solution {
    public int longestSubstring(String s, int k) {
        int n = s.length();
        if (k <= 1) {
            return n;
        }
        boolean[] seen = new boolean[26];
        int maxUnique = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (!seen[idx]) {
                seen[idx] = true;
                maxUnique++;
            }
        }
        int best = 0;
        for (int targetUnique = 1; targetUnique <= maxUnique; targetUnique++) {
            int[] freq = new int[26];
            int unique = 0;
            int atLeastK = 0;
            int left = 0;
            for (int right = 0; right < n; right++) {
                int idx = s.charAt(right) - 'a';
                if (freq[idx] == 0) {
                    unique++;
                }
                freq[idx]++;
                if (freq[idx] == k) {
                    atLeastK++;
                }
                while (unique > targetUnique) {
                    int lidx = s.charAt(left++) - 'a';
                    if (freq[lidx] == k) {
                        atLeastK--;
                    }
                    freq[lidx]--;
                    if (freq[lidx] == 0) {
                        unique--;
                    }
                }
                if (unique == targetUnique && unique == atLeastK) {
                    int cur = right - left + 1;
                    if (cur > best) {
                        best = cur;
                    }
                }
            }
        }
        return best;
    }
}
