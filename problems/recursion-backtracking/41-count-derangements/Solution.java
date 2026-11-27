class Solution {
    public int countDerangements(int n) {
        if (n == 1) return 0;
        if (n == 2) return 1;
        int prev2 = 0, prev1 = 1;
        for (int i = 3; i <= n; i++) {
            int cur = (i - 1) * (prev1 + prev2);
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
}
