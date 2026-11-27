class Solution {
    public int maxUniqueSplit(String s) {
        int[] best = new int[1];
        dfs(s, 0, new HashSet<>(), best);
        return best[0];
    }

    private void dfs(String s, int start, Set<String> seen, int[] best) {
        int n = s.length();
        if (start == n) {
            if (seen.size() > best[0]) best[0] = seen.size();
            return;
        }
        if (seen.size() + (n - start) <= best[0]) return;
        for (int end = start + 1; end <= n; end++) {
            String sub = s.substring(start, end);
            if (seen.add(sub)) {
                dfs(s, end, seen, best);
                seen.remove(sub);
            }
        }
    }
}
