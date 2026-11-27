class Solution {
    public String[] expand(String s) {
        List<List<Character>> groups = new ArrayList<>();
        int i = 0, n = s.length();
        while (i < n) {
            if (s.charAt(i) == '{') {
                int j = s.indexOf('}', i);
                List<Character> opts = new ArrayList<>();
                for (int k = i + 1; k < j; k++) {
                    char ch = s.charAt(k);
                    if (ch != ',') {
                        opts.add(ch);
                    }
                }
                Collections.sort(opts);
                groups.add(opts);
                i = j + 1;
            } else {
                groups.add(List.of(s.charAt(i)));
                i++;
            }
        }
        List<String> res = new ArrayList<>();
        StringBuilder path = new StringBuilder(groups.size());
        dfs(groups, 0, path, res);
        return res.toArray(new String[0]);
    }
    private void dfs(List<List<Character>> groups, int idx, StringBuilder path, List<String> res) {
        if (idx == groups.size()) {
            res.add(path.toString());
            return;
        }
        for (char ch : groups.get(idx)) {
            path.append(ch);
            dfs(groups, idx + 1, path, res);
            path.deleteCharAt(path.length() - 1);
        }
    }
}
