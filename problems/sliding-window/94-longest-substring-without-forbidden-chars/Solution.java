class Solution {
    public int longestWithoutForbidden(String s, String forbidden) {
        boolean[] bad = new boolean[26];
        for (int i = 0; i < forbidden.length(); i++) {
            bad[forbidden.charAt(i) - 'a'] = true;
        }
        int cur = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
            if (bad[s.charAt(i) - 'a']) {
                cur = 0;
            } else {
                cur++;
                if (cur > ans) {
                    ans = cur;
                }
            }
        }
        return ans;
    }
}
