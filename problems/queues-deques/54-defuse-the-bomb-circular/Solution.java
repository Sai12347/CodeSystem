class Solution {
    public int[] decrypt(int[] code, int k) {
        int n = code.length;
        int[] res = new int[n];
        if (k == 0) return res;
        int start = k > 0 ? 1 : n + k;
        int end = k > 0 ? k : n - 1;
        int cur = 0;
        for (int i = start; i <= end; i++) cur += code[i % n];
        for (int i = 0; i < n; i++) {
            res[i] = cur;
            cur -= code[start % n];
            start++;
            end++;
            cur += code[end % n];
        }
        return res;
    }
}
