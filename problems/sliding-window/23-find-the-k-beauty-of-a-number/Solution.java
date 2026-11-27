class Solution {
    public int divisorSubstrings(int num, int k) {
        String s = Integer.toString(num);
        long mod = 1;
        for (int i = 0; i < k; i++) mod *= 10;
        long val = 0;
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            val = (val * 10 + (s.charAt(i) - '0')) % mod;
            if (i >= k - 1 && val != 0 && num % val == 0) {
                count++;
            }
        }
        return count;
    }
}
