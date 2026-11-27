class Solution {
    public int sumSubarrayMaxs(int[] arr) {
        final long MOD = 1_000_000_007L;
        int n = arr.length;
        int[] st = new int[n + 1];
        int top = 0;
        long ans = 0L;
        for (int i = 0; i <= n; i++) {
            while (top > 0 && (i == n || arr[st[top - 1]] <= arr[i])) {
                int mid = st[--top];
                long left = mid - (top > 0 ? st[top - 1] : -1);
                long right = i - mid;
                long contrib = (arr[mid] % MOD) * ((left * right) % MOD) % MOD;
                ans = (ans + contrib) % MOD;
            }
            st[top++] = i;
        }
        return (int) ans;
    }
}
