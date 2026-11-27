class Solution {
    public int countAnagramSubstrings(String s, String p) {
        int n = s.length(), m = p.length();
        if (m > n) {
            return 0;
        }
        int[] diff = new int[26];
        for (int i = 0; i < m; i++) {
            diff[p.charAt(i) - 'a']--;
        }
        int nonzero = 0;
        for (int x : diff) {
            if (x != 0) {
                nonzero++;
            }
        }
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (diff[idx] == 0) nonzero++;
            diff[idx]++;
            if (diff[idx] == 0) nonzero--;
            if (i >= m) {
                int out = s.charAt(i - m) - 'a';
                if (diff[out] == 0) nonzero++;
                diff[out]--;
                if (diff[out] == 0) nonzero--;
            }
            if (i >= m - 1 && nonzero == 0) {
                ans++;
            }
        }
        return ans;
    }
}
