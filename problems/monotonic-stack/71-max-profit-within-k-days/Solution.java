class Solution {
    public int maxProfitWithinKDays(int[] prices, int k) {
        int n = prices.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int best = 0;
        for (int j = 0; j < n; j++) {
            while (head < tail && dq[head] < j - k) {
                head++;
            }
            int p = prices[j];
            if (head < tail) {
                int profit = p - prices[dq[head]];
                if (profit > best) {
                    best = profit;
                }
            }
            while (head < tail && prices[dq[tail - 1]] >= p) {
                tail--;
            }
            dq[tail++] = j;
        }
        return best;
    }
}
