class Solution {
    public int longestWithinBudget(int[] cost, int maxCost) {
        int left = 0;
        long cur = 0;
        int ans = 0;
        for (int right = 0; right < cost.length; right++) {
            cur += cost[right];
            while (cur > maxCost) {
                cur -= cost[left++];
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;
    }
}
