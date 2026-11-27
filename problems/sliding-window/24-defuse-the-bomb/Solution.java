class Solution {
    public int[] decrypt(int[] code, int k) {
        int n = code.length;
        int[] ans = new int[n];
        if (k == 0) return ans;
        int start = k > 0 ? 1 : n + k;
        int end = k > 0 ? k : n - 1;
        int windowSum = 0;
        for (int idx = start; idx <= end; idx++) {
            windowSum += code[idx % n];
        }
        for (int i = 0; i < n; i++) {
            ans[i] = windowSum;
            windowSum -= code[start % n];
            start++;
            end++;
            windowSum += code[end % n];
        }
        return ans;
    }
}
