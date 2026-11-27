class Solution {
    public int[] numsSameConsecDiff(int n, int k) {
        List<Integer> res = new ArrayList<>();
        for (int d = 1; d <= 9; d++) {
            dfs(n - 1, d, k, res);
        }
        int[] out = new int[res.size()];
        for (int i = 0; i < res.size(); i++) {
            out[i] = res.get(i);
        }
        return out;
    }
    private void dfs(int rem, int num, int k, List<Integer> res) {
        if (rem == 0) {
            res.add(num);
            return;
        }
        int last = num % 10;
        if (last + k <= 9) {
            dfs(rem - 1, num * 10 + last + k, k, res);
        }
        if (k > 0 && last - k >= 0) {
            dfs(rem - 1, num * 10 + last - k, k, res);
        }
    }
}
