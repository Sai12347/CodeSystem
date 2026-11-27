class Solution {
    public int[] vowelStrings(String[] words, int[][] queries) {
        int n = words.length;
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) {
            String w = words[i];
            char a = w.charAt(0);
            char b = w.charAt(w.length() - 1);
            boolean ok = (a == 'a' || a == 'e' || a == 'i' || a == 'o' || a == 'u')
                    && (b == 'a' || b == 'e' || b == 'i' || b == 'o' || b == 'u');
            pref[i + 1] = pref[i] + (ok ? 1 : 0);
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            ans[i] = pref[queries[i][1] + 1] - pref[queries[i][0]];
        }
        return ans;
    }
}
