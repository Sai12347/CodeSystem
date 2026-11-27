class Solution {
    public boolean splitString(String s) {
        int n = s.length();
        for (int i = 1; i < n; i++) {
            BigInteger first = new BigInteger(s.substring(0, i));
            if (dfs(s, i, first.subtract(BigInteger.ONE))) {
                return true;
            }
        }
        return false;
    }
    private boolean dfs(String s, int idx, BigInteger target) {
        int n = s.length();
        if (idx == n) {
            return true;
        }
        if (target.signum() < 0) {
            return false;
        }
        BigInteger val = BigInteger.ZERO;
        for (int j = idx; j < n; j++) {
            val = val.multiply(BigInteger.TEN).add(BigInteger.valueOf(s.charAt(j) - '0'));
            int cmp = val.compareTo(target);
            if (cmp == 0 && dfs(s, j + 1, target.subtract(BigInteger.ONE))) {
                return true;
            }
            if (cmp > 0) {
                break;
            }
        }
        return false;
    }
}
