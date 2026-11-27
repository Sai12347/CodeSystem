class Solution {
    public List<String> generateAbbreviations(String word) {
        List<String> res = new ArrayList<>();
        StringBuilder sb = new StringBuilder();
        dfs(word, 0, 0, sb, res);
        return res;
    }
    private void dfs(String word, int idx, int abbr, StringBuilder sb, List<String> res) {
        int len = sb.length();
        if (idx == word.length()) {
            if (abbr > 0) {
                sb.append(abbr);
            }
            res.add(sb.toString());
            sb.setLength(len);
            return;
        }
        dfs(word, idx + 1, abbr + 1, sb, res);
        if (abbr > 0) {
            sb.append(abbr);
        }
        sb.append(word.charAt(idx));
        dfs(word, idx + 1, 0, sb, res);
        sb.setLength(len);
    }
}
