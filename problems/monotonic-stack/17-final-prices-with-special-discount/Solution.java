class Solution {
    public int[] finalPrices(int[] prices) {
        int n = prices.length;
        int[] res = Arrays.copyOf(prices, n);
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] >= p) {
                res[st[--top]] -= p;
            }
            st[top++] = i;
        }
        return res;
    }
}
