class Solution {
    public List<String> removeInvalidParentheses(String s) {
        int remL = 0, remR = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            if (ch == '(') {
                remL++;
            } else if (ch == ')') {
                if (remL > 0) remL--;
                else remR++;
            }
        }
        int[] sufR = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            sufR[i] = sufR[i + 1] + (s.charAt(i) == ')' ? 1 : 0);
        }
        Set<String> res = new HashSet<>();
        StringBuilder path = new StringBuilder();
        dfs(s, 0, remL, remR, 0, sufR, path, res);
        List<String> ans = new ArrayList<>(res);
        Collections.sort(ans);
        return ans;
    }

    private void dfs(String s, int idx, int rl, int rr, int opened, int[] sufR, StringBuilder path, Set<String> res) {
        int n = s.length();
        if (opened < 0 || opened > sufR[idx] || n - idx < rl + rr) return;
        if (idx == n) {
            if (rl == 0 && rr == 0 && opened == 0) {
                res.add(path.toString());
            }
            return;
        }
        char ch = s.charAt(idx);
        if (ch == '(') {
            if (rl > 0) dfs(s, idx + 1, rl - 1, rr, opened, sufR, path, res);
            path.append(ch);
            dfs(s, idx + 1, rl, rr, opened + 1, sufR, path, res);
            path.deleteCharAt(path.length() - 1);
        } else if (ch == ')') {
            if (rr > 0) dfs(s, idx + 1, rl, rr - 1, opened, sufR, path, res);
            if (opened > 0) {
                path.append(ch);
                dfs(s, idx + 1, rl, rr, opened - 1, sufR, path, res);
                path.deleteCharAt(path.length() - 1);
            }
        } else {
            path.append(ch);
            dfs(s, idx + 1, rl, rr, opened, sufR, path, res);
            path.deleteCharAt(path.length() - 1);
        }
    }
}
