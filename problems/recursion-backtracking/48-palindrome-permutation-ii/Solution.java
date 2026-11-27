class Solution {
    public List<String> generatePalindromes(String s) {
        int[] cnt = new int[26];
        for (int i = 0; i < s.length(); i++) {
            cnt[s.charAt(i) - 'a']++;
        }
        String mid = "";
        int oddCount = 0;
        StringBuilder halfSb = new StringBuilder();
        for (int c = 0; c < 26; c++) {
            if ((cnt[c] & 1) == 1) {
                oddCount++;
                mid = String.valueOf((char) ('a' + c));
            }
            for (int k = 0; k < cnt[c] / 2; k++) {
                halfSb.append((char) ('a' + c));
            }
        }
        List<String> res = new ArrayList<>();
        if (oddCount > 1) {
            return res;
        }
        char[] half = halfSb.toString().toCharArray();
        boolean[] used = new boolean[half.length];
        StringBuilder path = new StringBuilder(half.length);
        dfs(half, used, path, mid, res);
        return res;
    }
    private void dfs(char[] half, boolean[] used, StringBuilder path, String mid, List<String> res) {
        if (path.length() == half.length) {
            String left = path.toString();
            String right = new StringBuilder(left).reverse().toString();
            res.add(left + mid + right);
            return;
        }
        for (int i = 0; i < half.length; i++) {
            if (used[i]) {
                continue;
            }
            if (i > 0 && half[i] == half[i - 1] && !used[i - 1]) {
                continue;
            }
            used[i] = true;
            path.append(half[i]);
            dfs(half, used, path, mid, res);
            path.deleteCharAt(path.length() - 1);
            used[i] = false;
        }
    }
}
