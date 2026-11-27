class Solution {
    public String smallestSubsequence(String s) {
        int n = s.length();
        int[] last = new int[26];
        for (int i = 0; i < n; i++) {
            last[s.charAt(i) - 'a'] = i;
        }
        char[] st = new char[26];
        int top = 0;
        boolean[] inSt = new boolean[26];
        for (int i = 0; i < n; i++) {
            char c = s.charAt(i);
            int idx = c - 'a';
            if (inSt[idx]) continue;
            while (top > 0 && st[top - 1] > c && last[st[top - 1] - 'a'] > i) {
                inSt[st[--top] - 'a'] = false;
            }
            st[top++] = c;
            inSt[idx] = true;
        }
        return new String(st, 0, top);
    }
}
