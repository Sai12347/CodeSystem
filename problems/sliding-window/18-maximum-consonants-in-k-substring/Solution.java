class Solution {
    public int maxConsonants(String s, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) {
            if (isConsonant(s.charAt(i))) cur++;
        }
        int best = cur;
        for (int i = k; i < s.length(); i++) {
            if (isConsonant(s.charAt(i))) cur++;
            if (isConsonant(s.charAt(i - k))) cur--;
            if (cur > best) {
                best = cur;
                if (best == k) return k;
            }
        }
        return best;
    }

    private boolean isConsonant(char c) {
        return c != 'a' && c != 'e' && c != 'i' && c != 'o' && c != 'u';
    }
}
