class Solution {
    public long sumOfStockSpans(int[] prices) {
        int n = prices.length;
        int[] st = new int[n];
        int top = 0;
        long total = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] <= p) {
                top--;
            }
            total += top > 0 ? (i - st[top - 1]) : (i + 1);
            st[top++] = i;
        }
        return total;
    }
}
