class Solution {
    public List<String> addOperators(String num, int target) {
        List<String> res = new ArrayList<>();
        StringBuilder expr = new StringBuilder();
        dfs(num, target, 0, 0L, 0L, expr, res);
        return res;
    }
    private void dfs(String num, int target, int idx, long curVal, long lastTerm, StringBuilder expr, List<String> res) {
        int n = num.length();
        if (idx == n) {
            if (curVal == target) {
                res.add(expr.toString());
            }
            return;
        }
        int baseLen = expr.length();
        long val = 0;
        for (int end = idx; end < n; end++) {
            if (end > idx && num.charAt(idx) == '0') {
                break;
            }
            val = val * 10 + (num.charAt(end) - '0');
            if (idx == 0) {
                expr.append(num, idx, end + 1);
                dfs(num, target, end + 1, val, val, expr, res);
                expr.setLength(baseLen);
            } else {
                expr.append('+').append(num, idx, end + 1);
                dfs(num, target, end + 1, curVal + val, val, expr, res);
                expr.setLength(baseLen);

                expr.append('-').append(num, idx, end + 1);
                dfs(num, target, end + 1, curVal - val, -val, expr, res);
                expr.setLength(baseLen);

                expr.append('*').append(num, idx, end + 1);
                dfs(num, target, end + 1, curVal - lastTerm + lastTerm * val, lastTerm * val, expr, res);
                expr.setLength(baseLen);
            }
        }
    }
}
