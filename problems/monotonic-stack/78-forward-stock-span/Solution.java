class Solution {
    public int[] forwardStockSpans(int[] prices) {
        int n = prices.length;
        int[] span = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] <= p) {
                top--;
            }
            span[i] = top > 0 ? st[top - 1] - i : n - i;
            st[top++] = i;
        }
        return span;
    }
}
