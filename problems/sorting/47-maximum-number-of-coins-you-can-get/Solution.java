class Solution {
    public long maxCoins(int[] piles) {
        int[] s = Arrays.copyOf(piles, piles.length);
        Arrays.sort(s);
        int n = s.length / 3;
        long total = 0;
        for (int i = n; i < s.length; i += 2) {
            total += s[i];
        }
        return total;
    }
}
