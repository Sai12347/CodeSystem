class Solution {
    public List<String> kLengthStrings(String chars, int k) {
        List<String> res = new ArrayList<>();
        StringBuilder path = new StringBuilder(k);
        dfs(chars, k, path, res);
        return res;
    }
    private void dfs(String chars, int k, StringBuilder path, List<String> res) {
        if (path.length() == k) {
            res.add(path.toString());
            return;
        }
        for (int i = 0; i < chars.length(); i++) {
            path.append(chars.charAt(i));
            dfs(chars, k, path, res);
            path.deleteCharAt(path.length() - 1);
        }
    }
}
