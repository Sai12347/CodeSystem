class Solution {
    public int[] daysUntilPriceDrops(int[] prices) {
        int n = prices.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] > p) {
                int idx = st[--top];
                res[idx] = i - idx;
            }
            st[top++] = i;
        }
        return res;
    }
}
