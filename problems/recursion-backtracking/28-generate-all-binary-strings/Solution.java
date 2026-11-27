class Solution {
    public List<String> generateBinaryStrings(int n) {
        List<String> res = new ArrayList<>(1 << n);
        char[] buf = new char[n];
        dfs(0, buf, res);
        return res;
    }

    private void dfs(int idx, char[] buf, List<String> res) {
        if (idx == buf.length) {
            res.add(new String(buf));
            return;
        }
        buf[idx] = '0';
        dfs(idx + 1, buf, res);
        buf[idx] = '1';
        dfs(idx + 1, buf, res);
    }
}
