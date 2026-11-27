class Solution {
    public List<String> allSubsequences(String s) {
        List<String> res = new ArrayList<>((1 << s.length()) - 1);
        StringBuilder sb = new StringBuilder();
        dfs(s, 0, sb, res);
        Collections.sort(res);
        return res;
    }

    private void dfs(String s, int idx, StringBuilder sb, List<String> res) {
        if (idx == s.length()) {
            if (sb.length() > 0) res.add(sb.toString());
            return;
        }
        sb.append(s.charAt(idx));
        dfs(s, idx + 1, sb, res);
        sb.deleteCharAt(sb.length() - 1);
        dfs(s, idx + 1, sb, res);
    }
}
