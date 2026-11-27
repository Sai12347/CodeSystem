class Solution {
    public List<String> findStrobogrammatic(int n) {
        List<String> res = new ArrayList<>();
        char[] buf = new char[n];
        dfs(0, n - 1, buf, res);
        return res;
    }

    private static final char[][] PAIRS = {{'0', '0'}, {'1', '1'}, {'6', '9'}, {'8', '8'}, {'9', '6'}};
    private static final char[] MIDS = {'0', '1', '8'};

    private void dfs(int lo, int hi, char[] buf, List<String> res) {
        if (lo > hi) {
            res.add(new String(buf));
            return;
        }
        if (lo == hi) {
            for (char d : MIDS) {
                buf[lo] = d;
                res.add(new String(buf));
            }
            return;
        }
        for (char[] p : PAIRS) {
            if (lo == 0 && p[0] == '0') continue;
            buf[lo] = p[0];
            buf[hi] = p[1];
            dfs(lo + 1, hi - 1, buf, res);
        }
    }
}
