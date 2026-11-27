class Solution {
    public List<String> distinctPermutations(String s) {
        char[] chars = s.toCharArray();
        Arrays.sort(chars);
        boolean[] used = new boolean[chars.length];
        StringBuilder path = new StringBuilder(chars.length);
        List<String> res = new ArrayList<>();
        dfs(chars, used, path, res);
        return res;
    }
    private void dfs(char[] chars, boolean[] used, StringBuilder path, List<String> res) {
        if (path.length() == chars.length) {
            res.add(path.toString());
            return;
        }
        for (int i = 0; i < chars.length; i++) {
            if (used[i]) {
                continue;
            }
            if (i > 0 && chars[i] == chars[i - 1] && !used[i - 1]) {
                continue;
            }
            used[i] = true;
            path.append(chars[i]);
            dfs(chars, used, path, res);
            path.deleteCharAt(path.length() - 1);
            used[i] = false;
        }
    }
}
