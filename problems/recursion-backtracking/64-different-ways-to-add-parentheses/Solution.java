class Solution {
    public List<Integer> diffWaysToCompute(String expression) {
        Map<String, List<Integer>> memo = new HashMap<>();
        return solve(expression, memo);
    }
    private List<Integer> solve(String expr, Map<String, List<Integer>> memo) {
        if (memo.containsKey(expr)) {
            return memo.get(expr);
        }
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < expr.length(); i++) {
            char ch = expr.charAt(i);
            if (ch == '+' || ch == '-' || ch == '*') {
                List<Integer> left = solve(expr.substring(0, i), memo);
                List<Integer> right = solve(expr.substring(i + 1), memo);
                for (int a : left) {
                    for (int b : right) {
                        if (ch == '+') {
                            res.add(a + b);
                        } else if (ch == '-') {
                            res.add(a - b);
                        } else {
                            res.add(a * b);
                        }
                    }
                }
            }
        }
        if (res.isEmpty()) {
            res.add(Integer.parseInt(expr));
        }
        memo.put(expr, res);
        return res;
    }
}
