class Solution {
    public boolean wordPatternMatch(String pattern, String s) {
        Map<Character, String> p2s = new HashMap<>();
        Set<String> used = new HashSet<>();
        return dfs(pattern, s, 0, 0, p2s, used);
    }

    private boolean dfs(String pattern, String s, int pi, int si, Map<Character, String> p2s, Set<String> used) {
        int m = pattern.length(), n = s.length();
        if (pi == m && si == n) return true;
        if (pi == m || si == n) return false;
        char ch = pattern.charAt(pi);
        if (p2s.containsKey(ch)) {
            String w = p2s.get(ch);
            if (!s.startsWith(w, si)) return false;
            return dfs(pattern, s, pi + 1, si + w.length(), p2s, used);
        }
        int cnt = 0, otherMin = 0;
        for (int k = pi; k < m; k++) {
            char c = pattern.charAt(k);
            if (c == ch) cnt++;
            else if (p2s.containsKey(c)) otherMin += p2s.get(c).length();
            else otherMin++;
        }
        int maxLen = (n - si - otherMin) / cnt;
        if (maxLen < 1) return false;
        for (int len = 1; len <= maxLen; len++) {
            String sub = s.substring(si, si + len);
            if (used.contains(sub)) continue;
            p2s.put(ch, sub);
            used.add(sub);
            if (dfs(pattern, s, pi + 1, si + len, p2s, used)) return true;
            p2s.remove(ch);
            used.remove(sub);
        }
        return false;
    }
}
