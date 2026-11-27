class Solution {
    public int[] strictStockSpans(int[] prices) {
        int n = prices.length;
        int[] span = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] < p) {
                top--;
            }
            span[i] = top > 0 ? i - st[top - 1] : i + 1;
            st[top++] = i;
        }
        return span;
    }
}
