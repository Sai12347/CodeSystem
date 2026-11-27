class Solution {
    public int totalStrength(int[] strength) {
        final long MOD = 1_000_000_007L;
        int n = strength.length;
        int[] left = new int[n];
        int[] right = new int[n];
        Arrays.fill(left, -1);
        Arrays.fill(right, n);
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = strength[i];
            while (top > 0 && strength[st[top - 1]] >= x) {
                right[st[--top]] = i;
            }
            if (top > 0) {
                left[i] = st[top - 1];
            }
            st[top++] = i;
        }

        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = (pref[i] + strength[i]) % MOD;
        }
        long[] pp = new long[n + 2];
        for (int i = 0; i <= n; i++) {
            pp[i + 1] = (pp[i] + pref[i]) % MOD;
        }

        long ans = 0L;
        for (int i = 0; i < n; i++) {
            int l = left[i];
            int r = right[i];
            long lCnt = i - l;
            long rCnt = r - i;
            long pos = (pp[r + 1] - pp[i + 1] + MOD) % MOD;
            long neg = (pp[i + 1] - pp[l + 1] + MOD) % MOD;
            long subSum = (lCnt * pos % MOD - rCnt * neg % MOD + MOD) % MOD;
            ans = (ans + (strength[i] % MOD) * subSum % MOD) % MOD;
        }
        return (int) ans;
    }
}
