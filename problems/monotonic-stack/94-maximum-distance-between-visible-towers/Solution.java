class Solution {
    public int maxVisibleDistance(int[] heights) {
        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        int ans = 1;
        for (int j = 0; j < n; j++) {
            int h = heights[j];
            while (top > 0 && heights[st[top - 1]] < h) {
                int d = j - st[--top];
                if (d > ans) {
                    ans = d;
                }
            }
            if (top > 0) {
                int d = j - st[top - 1];
                if (d > ans) {
                    ans = d;
                }
                if (heights[st[top - 1]] == h) {
                    top--;
                }
            }
            st[top++] = j;
        }
        return ans;
    }
}
