class Solution {
    public String findSmallestMissingBinaryString(String[] nums) {
        int n = nums.length;
        Set<String> present = new HashSet<>(Arrays.asList(nums));
        char[] buf = new char[n];
        String[] ans = new String[1];
        dfs(0, n, buf, present, ans);
        return ans[0];
    }

    private boolean dfs(int idx, int n, char[] buf, Set<String> present, String[] ans) {
        if (idx == n) {
            String cand = new String(buf);
            if (!present.contains(cand)) {
                ans[0] = cand;
                return true;
            }
            return false;
        }
        buf[idx] = '0';
        if (dfs(idx + 1, n, buf, present, ans)) return true;
        buf[idx] = '1';
        return dfs(idx + 1, n, buf, present, ans);
    }
}
