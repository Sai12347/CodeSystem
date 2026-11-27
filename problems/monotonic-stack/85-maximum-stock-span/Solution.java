class Solution {
    public int maxStockSpan(int[] prices) {
        int n = prices.length;
        int[] st = new int[n];
        int top = 0;
        int best = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] <= p) {
                top--;
            }
            int span = top > 0 ? (i - st[top - 1]) : (i + 1);
            if (span > best) {
                best = span;
            }
            st[top++] = i;
        }
        return best;
    }
}
