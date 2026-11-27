class Solution {
    public List<String> validBinaryStrings(int n) {
        List<String> res = new ArrayList<>();
        char[] buf = new char[n];
        dfs(0, false, buf, res);
        return res;
    }

    private void dfs(int idx, boolean prevOne, char[] buf, List<String> res) {
        if (idx == buf.length) {
            res.add(new String(buf));
            return;
        }
        buf[idx] = '0';
        dfs(idx + 1, false, buf, res);
        if (!prevOne) {
            buf[idx] = '1';
            dfs(idx + 1, true, buf, res);
        }
    }
}
