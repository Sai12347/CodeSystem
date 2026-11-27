class Solution {
    public long countMutuallyVisiblePairs(int[] heights) {
        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int h : heights) {
            while (top > 0 && st[top - 1] < h) {
                top--;
                ans++;
            }
            if (top > 0) {
                ans++;
                if (st[top - 1] == h) {
                    top--;
                }
            }
            st[top++] = h;
        }
        return ans;
    }
}
