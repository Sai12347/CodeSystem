class Solution {
    public int numOfSubarrays(int[] arr) {
        final long MOD = 1_000_000_007L;
        long even = 1;
        long odd = 0;
        int parity = 0;
        long ans = 0;
        for (int x : arr) {
            parity ^= (x & 1);
            if (parity == 1) {
                ans += even;
                odd++;
            } else {
                ans += odd;
                even++;
            }
        }
        return (int) (ans % MOD);
    }
}
