class Solution {
    public long sumVisiblePairDistances(int[] heights) {
        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int j = 0; j < n; j++) {
            int h = heights[j];
            while (top > 0 && heights[st[top - 1]] < h) {
                ans += j - st[--top];
            }
            if (top > 0) {
                ans += j - st[top - 1];
                if (heights[st[top - 1]] == h) {
                    top--;
                }
            }
            st[top++] = j;
        }
        return ans;
    }
}
