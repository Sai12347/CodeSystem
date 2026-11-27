class Solution {
    public List<String> letterCasePermutation(String s) {
        List<String> res = new ArrayList<>();
        char[] buf = s.toCharArray();
        dfs(0, buf, res);
        return res;
    }

    private void dfs(int idx, char[] buf, List<String> res) {
        if (idx == buf.length) {
            res.add(new String(buf));
            return;
        }
        char ch = buf[idx];
        if (Character.isLetter(ch)) {
            buf[idx] = Character.toLowerCase(ch);
            dfs(idx + 1, buf, res);
            buf[idx] = Character.toUpperCase(ch);
            dfs(idx + 1, buf, res);
        } else {
            dfs(idx + 1, buf, res);
        }
    }
}
